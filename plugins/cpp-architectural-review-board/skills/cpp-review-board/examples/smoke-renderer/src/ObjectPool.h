#pragma once
#include "smoke/RenderObject.h"
#include <limits>
#include <optional>
#include <vector>
#include <stdexcept>
namespace sample {
class Slots {
    struct Cell {
        std::optional<Item> value;
        std::uint64_t version = 1;
    };
    std::vector<Cell> cells;
    std::vector<std::uint32_t> freeIds;
public:
    Key create(Item value) {
        if (freeIds.empty()) {
            if (cells.size() >= std::numeric_limits<std::uint32_t>::max())
                throw std::length_error("slot limit");
            cells.push_back(Cell{value, 1});
            return {static_cast<std::uint32_t>(cells.size() - 1), 1};
        }
        auto i = freeIds.back();
        freeIds.pop_back();
        cells[i].value = value;
        return {i, cells[i].version};
    }
    bool erase(Key key) {
        if (key.slot >= cells.size()) return false;
        auto& cell = cells[key.slot];
        if (!cell.value || cell.version != key.version) return false;
        if (cell.version < std::numeric_limits<std::uint64_t>::max()) {
            freeIds.push_back(key.slot);
            ++cell.version;
        }
        cell.value.reset();
        return true;
    }
    template<class Visit> void each(Visit visit) const {
        for (const auto& cell : cells) if (cell.value) visit(*cell.value);
    }
};
}
