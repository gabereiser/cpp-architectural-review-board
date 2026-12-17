#pragma once
#include <cstdint>
#include <list>
#include <unordered_map>
namespace sample {
// A four-entry material history. A stand-in for a shader cache.
class Recent {
    std::list<std::uint16_t> byAge;
    std::unordered_map<std::uint16_t, decltype(byAge)::iterator> lookup;
public:
    Recent() = default;
    Recent(const Recent&) = delete;
    Recent& operator=(const Recent&) = delete;
    void touch(std::uint16_t id) {
        auto it = lookup.find(id);
        if (it != lookup.end()) {
            byAge.splice(byAge.begin(), byAge, it->second);
            return;
        }
        byAge.push_front(id);
        try { lookup.emplace(id, byAge.begin()); }
        catch (...) { byAge.pop_front(); throw; }
        if (byAge.size() > 4) {
            lookup.erase(byAge.back());
            byAge.pop_back();
        }
    }
};
}
