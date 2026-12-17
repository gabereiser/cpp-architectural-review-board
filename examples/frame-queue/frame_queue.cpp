// A single-threaded simulation drains a fixed buffer at the end of each tick.
// Input may retry a rejected burst on the next tick. Accepted events must run once.
#include <array>
#include <cstddef>
#include <iostream>
#include <vector>

enum class Admission { incremental, whole_burst };

template<Admission policy>
class FrameQueue {
    std::array<int, 3> entries{};
    std::size_t used = 0;

public:
    // The IDs stand in for non-throwing, fixed-size gameplay events.
    bool submit(const std::vector<int>& burst) {
        if constexpr (policy == Admission::whole_burst) {
            if (burst.size() > entries.size() - used) return false;
        }
        for (int id : burst) {
            if (used == entries.size()) return false;
            entries[used++] = id;
        }
        return true;
    }

    void drain(std::vector<int>& applied) {
        for (std::size_t i = 0; i < used; ++i) applied.push_back(entries[i]);
        used = 0;
    }
};

template<Admission policy>
std::vector<int> replay() {
    FrameQueue<policy> queue;
    std::vector<int> applied;
    queue.submit({10, 11});
    const std::vector<int> burst{20, 21};
    bool retry = !queue.submit(burst);
    queue.drain(applied);
    if (retry) queue.submit(burst);
    queue.drain(applied);
    return applied;
}

bool check_limits() {
    FrameQueue<Admission::whole_burst> queue;
    std::vector<int> applied;
    if (!queue.submit({}) || queue.submit({1, 2, 3, 4})) return false;
    if (!queue.submit({1, 2, 3}) || queue.submit({4})) return false;
    queue.drain(applied);
    queue.drain(applied);
    return applied == std::vector<int>{1, 2, 3};
}

int main() {
    const auto current = replay<Admission::incremental>();
    const auto candidate = replay<Admission::whole_burst>();
    for (int id : current) std::cout << id << ' ';
    std::cout << '\n';
    for (int id : candidate) std::cout << id << ' ';
    std::cout << '\n';
    return current == std::vector<int>{10, 11, 20, 20, 21}
        && candidate == std::vector<int>{10, 11, 20, 21}
        && check_limits() ? 0 : 1;
}
