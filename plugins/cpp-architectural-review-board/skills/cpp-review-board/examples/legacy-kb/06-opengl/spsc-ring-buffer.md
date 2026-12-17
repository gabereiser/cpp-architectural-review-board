# A queue for one writer and one reader

The writer publishes an updated write position after filling a slot. The reader publishes an updated read position after copying the value. Each side observes the other position before accessing shared storage.

One common convention reserves a slot to separate a full queue from an empty one. With a fixed array, the caller must decide what to do if there is no room.
