#include "RenderQueue.h"
#include <algorithm>
#include <limits>
namespace sample {
Entry project(Item item) {
    double depth = std::clamp((double(item.z) + 1.0) / 2.0, 0.0, 1.0);
    auto d = static_cast<std::uint32_t>(depth * std::numeric_limits<std::uint32_t>::max());
    return {(std::uint64_t(item.layer) << 48) | (std::uint64_t(item.material) << 32) | d,
            item.material};
}
void arrange(std::vector<Entry>& queue) {
    std::stable_sort(queue.begin(), queue.end(),
        [](Entry a, Entry b) { return a.order < b.order; });
}
}
