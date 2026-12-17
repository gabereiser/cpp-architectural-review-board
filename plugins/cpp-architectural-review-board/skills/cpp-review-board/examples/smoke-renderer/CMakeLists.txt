cmake_minimum_required(VERSION 3.16)
project(frame_sample LANGUAGES CXX)
add_library(frame_sample src/Renderer.cpp src/RenderQueue.cpp
            src/RenderThread.cpp src/OpenGLBackend.cpp)
target_compile_features(frame_sample PUBLIC cxx_std_17)
target_include_directories(frame_sample PUBLIC include PRIVATE src)
