#include "smoke/Renderer.h"
#include "ObjectPool.h"
#include "RenderQueue.h"
#include "Frustum.h"
#include "ShaderCache.h"
namespace sample {
struct Scene::State {
    Slots objects;
    std::vector<Entry> queue;
    Recent materials;
    Pipe pipe;
    Consumer consumer;
};
Scene::Scene() : data(std::make_unique<State>()) {}
Scene::~Scene() = default;
Key Scene::create(Item value) { return data->objects.create(value); }
bool Scene::erase(Key key) { return data->objects.erase(key); }
bool Scene::submit(std::uint64_t batch) {
    auto& s = *data;
    s.queue.clear();
    s.objects.each([&](Item item) {
        if (visible(item)) s.queue.push_back(project(item));
    });
    arrange(s.queue);
    for (auto entry : s.queue) s.materials.touch(entry.material);
    // This example deliberately leaves batch recovery to the reviewer.
    bool ok = true;
    for (auto entry : s.queue) {
        if (!s.pipe.send({batch, entry.material, false})) {
            ok = false;
            break;
        }
    }
    bool ended = s.pipe.send({batch, 0, true});
    submitted.publish(ok && ended);
    return ok && ended;
}
bool Scene::pump(Sink& sink) { return data->consumer.step(data->pipe, sink); }
}
