#pragma once
#include "IRenderBackend.h"
#include "RenderSignal.h"
#include <memory>
namespace sample {
// One producer owns the scene. One consumer drives pump() with the same sink.
// Stop both callers before destruction. Do not reenter from a callback.
class Scene {
    struct State;
    std::unique_ptr<State> data;
public:
    Scene();
    ~Scene();
    Key create(Item value);
    bool erase(Key key);
    Notice submitted;
    bool submit(std::uint64_t batch);
    bool pump(Sink& sink);
};
}
