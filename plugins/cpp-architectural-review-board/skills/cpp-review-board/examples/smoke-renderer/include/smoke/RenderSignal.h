#pragma once
#include <functional>
#include <vector>
namespace sample {
// Register listeners before submitting. Do not mutate this list during callbacks.
struct Notice {
    std::vector<std::function<void(bool)>> listeners;
    void publish(bool accepted) const {
        for (auto const& notify : listeners) notify(accepted);
    }
};
}
