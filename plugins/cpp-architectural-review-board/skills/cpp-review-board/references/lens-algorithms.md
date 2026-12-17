# Algorithms and workload

Select algorithms that change correctness, latency or scale. Include maintenance work such as reclamation, eviction, sorting, compaction and invalidation. Find the caller that supplies inputs and consumes the result.

For each algorithm record the input contract, output, preconditions, main steps, invariants, termination, failure policy and source locations. Define variables such as allocated slots, live objects, active jobs and queue depth separately. Derive relevant time and space bounds. Include preprocessing, repeated calls, temporary allocations and update frequency. Distinguish amortized, average and worst-case behavior.

Walk a small input by hand. Include ties, empty or saturated queues, repeated calls, boundary values, exceptional inputs and any determinism requirement. Trace packed fields from their actual widths. Check overflow, floating-point conversion, comparison order and invalid input behavior. Compare a realistic alternative using the same example and cost model.

Report measured results only with the build, machine, data and measurement method. For an unmeasured concern suggest a discriminating experiment, such as varying the fraction of live slots while holding the live count fixed. A cheaper operation can still increase total frame cost.

Record the workload assumptions that change the algorithm choice. Explain the crossover point if the evidence supports one.
