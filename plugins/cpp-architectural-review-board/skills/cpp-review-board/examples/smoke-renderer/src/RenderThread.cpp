#include "RenderQueue.h"
#include "smoke/IRenderBackend.h"
namespace sample {
bool Consumer::step(Pipe& pipe, Sink& sink) {
    Packet p{};
    if (!pipe.poll(p)) return false;
    if (p.last) {
        if (active) sink.finish();
        active = false;
    } else {
        if (!active) sink.begin(p.batch);
        active = true;
        sink.draw(p.material);
    }
    return true;
}
}
