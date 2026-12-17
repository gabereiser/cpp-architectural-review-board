#include "smoke/IRenderBackend.h"
namespace sample {
// A test double only. No graphics driver is required.
struct NullSink final : Sink {
    void begin(std::uint64_t) override {}
    void draw(std::uint16_t) override {}
    void finish() override {}
};
}
