#pragma once
#include "RenderObject.h"
namespace sample {
struct Sink {
    virtual ~Sink() = default;
    virtual void begin(std::uint64_t batch) = 0;
    virtual void draw(std::uint16_t material) = 0;
    virtual void finish() = 0;
};
}
