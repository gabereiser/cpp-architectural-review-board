# Patterns and collaboration

Work backwards from variability and ownership. Trace the participants and show where the client selects, subscribes, dispatches or delegates. Include teardown and the cost of modifying the collaboration.

| Candidate | Evidence to seek | Question that tests the interpretation |
|---|---|---|
| Factory | Selection, construction and lifetime transfer | Is creation policy centralized or is this a constructor wrapper? |
| Strategy or backend interface | A caller delegates the same operation to interchangeable implementations | Where is the choice made? Is there just one implementation today? |
| Bridge | Two independently variable dimensions coupled by composition | Could either dimension actually vary without changing the other? |
| Observer | Registration, dispatch, unsubscribe and reentrancy rules | What keeps the target alive during notification? |
| Command | A request represented as data with an execution boundary | Can it be delayed, reordered, canceled or replayed safely? |
| State machine | Allowed transitions, guards and invalid events | Can an error leave a combination of flags that no transition accepts? |
| Pimpl or type erasure | Hidden representation or erased behavior | What recompilation, ownership or dispatch burden moves behind the interface? |

For each claim record the concrete roles, flow, value and cost. Label a resemblance when the code only partly matches the definition. Compare removing the indirection and introducing one real variation. Inspect test doubles separately. Avoid inferring intent from type names.

Give one worked interaction for each consequential pattern. Give custom designs the same scrutiny.
