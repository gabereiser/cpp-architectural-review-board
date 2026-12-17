#pragma once
#include <cstdint>
namespace sample {
struct Key {
    std::uint32_t slot;
    std::uint64_t version;
};
struct Item {
    float x, y, z, radius; // Finite clip-space coordinates. Radius is nonnegative.
    std::uint16_t layer, material;
};
struct Packet {
    std::uint64_t batch;
    std::uint16_t material;
    bool last;
};
}
