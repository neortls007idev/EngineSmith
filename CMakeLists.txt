cmake_minimum_required(VERSION 3.20)
project(EngineSmith)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Output directories
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/Binaries)
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/Binaries)
set(CMAKE_ARCHIVE_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/Intermediate)

# Helper macro for standard settings
macro(setup_smith_module name)
    target_compile_features(${name} PUBLIC cxx_std_20)
    # Turn on all warnings, treat as errors (optional, kept loose for now)
    if(MSVC)
        target_compile_options(${name} PRIVATE /W3 /MP)
    else()
        target_compile_options(${name} PRIVATE -Wall -Wextra)
    endif()
endmacro()

# --- Generated Modules ---

# Module: Core
add_library(Core SHARED
    "H:/Git/EngineSmith/Source/Core/Private/Core.cpp"
    "H:/Git/EngineSmith/Source/Core/Private/Reflection/ReflectionRegistry.cpp"
    "H:/Git/EngineSmith/Source/Core/Public/Core.gen.cpp"
    "H:/Git/EngineSmith/Source/Core/Public/Core.h"
    "H:/Git/EngineSmith/Source/Core/Public/ReflectionMacros.h"
    "H:/Git/EngineSmith/Source/Core/Public/Reflection/ReflectionRegistry.h"
)
target_include_directories(Core PUBLIC
    "H:/Git/EngineSmith/Source/Core/Public"
    "H:/Git/EngineSmith/Source/Core/Public"
)
target_include_directories(Core PRIVATE
    "H:/Git/EngineSmith/Source/Core/Private"
)
setup_smith_module(Core)

# Module: UnitTests
add_executable(UnitTests
    "H:/Git/EngineSmith/Source/Tests/ReflectionTests.cpp"
    "H:/Git/EngineSmith/Source/Tests/SimpleTest.h"
    "H:/Git/EngineSmith/Source/Tests/TestMain.cpp"
)
target_link_libraries(UnitTests PUBLIC Core)
setup_smith_module(UnitTests)

# Module: MyGame
add_executable(MyGame
    "H:/Git/EngineSmith/TestProject/Main.cpp"
)
target_link_libraries(MyGame PUBLIC Core)
setup_smith_module(MyGame)
