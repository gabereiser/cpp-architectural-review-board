#pragma once
#include "smoke/RenderObject.h"
#include <array>
#include <atomic>
namespace sample {
// Exactly one writer and one reader. One position distinguishes full from empty.
class Pipe {
    std::array<Packet, 8> slots{};
    std::atomic<unsigned> write{0}, read{0};
public:
    bool send(Packet p) {
        auto at = write.load(std::memory_order_relaxed);
        auto next = (at + 1) % slots.size();
        if (next == read.load(std::memory_order_acquire)) return false;
        slots[at] = p;
        write.store(static_cast<unsigned>(next), std::memory_order_release);
        return true;
    }
    bool poll(Packet& p) {
        auto at = read.load(std::memory_order_relaxed);
        if (at == write.load(std::memory_order_acquire)) return false;
        p = slots[at];
        read.store(static_cast<unsigned>((at + 1) % slots.size()), std::memory_order_release);
        return true;
    }
};
}
