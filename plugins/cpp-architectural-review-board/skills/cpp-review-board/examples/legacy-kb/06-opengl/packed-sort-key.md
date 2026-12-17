# Packed ordering

A wide integer can represent several priorities. Give the most important field the high bits and widen values before shifting. Sorting on one integer then compares the fields in priority order.

The field widths bound how many values each priority can represent. Quantization can turn distinct depths into ties. A stable sort keeps tied items in their input order.
