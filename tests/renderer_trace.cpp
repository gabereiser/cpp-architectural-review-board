// A deterministic schedule for the bundled C++ sample. No graphics driver needed.
#include "smoke/Renderer.h"
#include <cassert>
#include <iostream>
#include <vector>

struct RecordingSink final : sample::Sink {
    std::vector<std::uint64_t> batches;
    std::vector<std::uint16_t> draws;
    int finishes = 0;
    void begin(std::uint64_t batch) override { batches.push_back(batch); }
    void draw(std::uint16_t material) override { draws.push_back(material); }
    void finish() override { ++finishes; }
};

int main() {
    sample::Scene scene;
    RecordingSink sink;
    std::vector<bool> results;
    scene.submitted.listeners.emplace_back([&](bool ok) { results.push_back(ok); });
    auto drain = [&] { while (scene.pump(sink)) {} };
    auto add = [&](std::uint16_t id) { return scene.create({0, 0, 0, 0, 0, id}); };

    // An empty submission yields only a marker. No batch opens.
    assert(scene.submit(1));
    drain();
    assert(sink.batches.empty() && sink.finishes == 0);
    auto old = add(99);
    assert(scene.erase(old));
    auto current = add(6);
    assert(current.slot == old.slot && current.version != old.version);
    assert(!scene.erase(old));
    for (int i = 5; i > 0; --i) add(static_cast<std::uint16_t>(i));
    const auto hidden = scene.create({5, 0, 0, 0, 0, 77});
    assert(scene.submit(2));
    drain();
    assert((sink.draws == std::vector<std::uint16_t>{1, 2, 3, 4, 5, 6}));
    assert(sink.finishes == 1 && scene.erase(hidden));

    // Seven data packets leave no room for the marker until the next poll.
    auto seventh = add(7);
    assert(!scene.submit(3));
    drain();
    assert(sink.finishes == 1 && sink.draws.size() == 13);
    assert(scene.erase(seventh));
    assert(scene.submit(4));
    drain();
    assert((results == std::vector<bool>{true, true, false, true}));
    assert((sink.batches == std::vector<std::uint64_t>{2, 3}));
    assert(sink.finishes == 2 && sink.draws.size() == 19);
    std::cout << "Batch 4 accepted without begin(4), 13 draws in batch 3.\n";
}
