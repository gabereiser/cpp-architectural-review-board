# Preparing a submission

- `Scene::submit` collects visible items, sorts them and touches the history at `src/Renderer.cpp:18-25`.
- `project` packs layer, material and depth into a sort key and `arrange` sorts it stably at `src/RenderQueue.cpp:5-13`.
- `visible` compares absolute coordinates to an expanded cube at `src/Frustum.h:6-9`.
- `Slots::erase` checks the version before releasing an object at `src/ObjectPool.h:28-37`.
- `Scene::submit` attempts to enqueue a closing marker after the data packets at `src/Renderer.cpp:27-36`.
