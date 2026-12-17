# Can the caller retry a failed batch?

**Make admission all-or-nothing inside `FrameQueue::submit`.** The caller retries the whole burst on failure. The incremental implementation may already have applied the first event by the time the retry happens. The queue knows its remaining capacity and can reject the entire burst before changing its state.

This review covers [the C++17 sample](frame_queue.cpp), where the producer and consumer run in separate phases on one thread and events are non-throwing integer values. It makes no claim about a concurrent queue.

## Two ticks expose the problem

The queue holds three events. The producer starts with events 10 and 11 and then submits 20 and 21 together. The retry loop is in [`replay`](frame_queue.cpp#L35-L45). The current admission path checks capacity before each individual write in [`submit`](frame_queue.cpp#L17-L26).

| Operation | Incremental admission | Whole-burst admission |
|---|---|---|
| Tick 1, first submit | Queue holds 10, 11 | Queue holds 10, 11 |
| Submit 20, 21 | Accepts 20, then returns false | Returns false before either write |
| First drain | Applies 10, 11, 20 | Applies 10, 11 |
| Tick 2, retry and drain | Applies 20, 21 | Applies 20, 21 |
| Result | Event 20 runs twice | Every event runs once |

The [drain operation](frame_queue.cpp#L28-L31) clears the count after delivering every accepted entry. It has no information about the earlier failed call. Even a perfectly ordered single-threaded run duplicates the event.

## Which contract should change?

| Choice | Benefit | Cost |
|---|---|---|
| Keep incremental admission and a Boolean | Uses the last free slot | A caller cannot distinguish rejection from partial acceptance. Safe only with a stronger external guarantee, such as enforced idempotence. |
| Return the number accepted | Allows partial progress | Each caller must retain and retry the remainder. Some bursts span ticks. |
| Check space before the first write | Preserves the existing whole-burst retry rule | Can leave space unused and defer a burst. A burst larger than capacity can never fit. |

Keep the bounded array, integer payloads and single-threaded phases. The [candidate check](frame_queue.cpp#L18-L20) compares the burst size with remaining capacity. Because nothing else writes during this call and integer assignment cannot throw, the result stays valid through the copy.

**Next decision.** If oversized bursts are possible, distinguish permanent rejection from temporary pressure before enabling automatic retries. If partial progress is a requirement, choose the accepted-count contract. Multiple writers would require a separate reservation and publication protocol.

## Verify

Run from the repository root with a C++17 compiler.

```sh
c++ -std=c++17 -O2 examples/frame-queue/frame_queue.cpp -o frame-queue
./frame-queue
```

The first line reproduces the current behavior. The second shows the candidate.

```text
10 11 20 20 21
10 11 20 21
```

The executable [checks both traces](frame_queue.cpp#L57-L67) and [exercises empty input, exact fit, a full queue, oversize input and repeated drains](frame_queue.cpp#L47-L55). A zero exit code confirms those cases. It says nothing about latency or thread safety.
