#pragma once
#include "smoke/RenderObject.h"
#include "FrameRingBuffer.h"
#include <vector>
namespace sample {
struct Entry {
    std::uint64_t order;
    std::uint16_t material;
};
Entry project(Item item);
void arrange(std::vector<Entry>& queue);
struct Sink;
struct Consumer {
    bool active = false;
    bool step(Pipe& pipe, Sink& sink);
};
}
