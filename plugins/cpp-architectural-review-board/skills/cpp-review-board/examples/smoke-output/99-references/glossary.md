# Glossary

| Term | Meaning here | Related name |
|---|---|---|
| Admission | Permission to enter a bounded transport | Enqueue success |
| Batch | A logical group of data packets and its closing marker | Submission |
| Cell | One pool position with a version and optional value | Slot |
| Consumer | The single role calling `pump` | Reader |
| Generation | An identity version incremented on reuse | `Key::version` |
| LRU | Eviction of the least recently used entry | `Recent` |
| Marker | The packet whose `last` field is true | Terminator |
| Pimpl | The private implementation behind an owning pointer | `Scene::State` |
| Publication | The write that makes initialized data visible to a reader | Release store |
| Sink | The borrowed receiver of begin, draw and finish calls | Backend |
| SPSC | One producer and one consumer | `Pipe` contract |
| Stable sort | Equal keys keep the order they had before sorting | `arrange` |
