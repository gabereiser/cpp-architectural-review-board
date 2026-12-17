#pragma once
#include "smoke/RenderObject.h"
#include <cmath>
namespace sample {
// Reject spheres wholly outside an axis-aligned clip cube.
inline bool visible(Item item) {
    float limit = 1.0f + item.radius;
    return std::abs(item.x) <= limit && std::abs(item.y) <= limit
        && std::abs(item.z) <= limit;
}
}
