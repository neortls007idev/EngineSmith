# SmithBuildTool (SBT) & SmithHeaderTool (SHT) Architecture

## Executive Summary
EngineSmith employs a custom build toolchain ("SmithBuildTool") and reflection system ("SmithHeaderTool"). 

The system leverages **Python** for its frontend API (ease of extension) and **CMake** as the robust backend for solution generation and builds.

---

## 1. Architecture Overview

### A. SmithBuildTool (SBT) - The Build Manager
**Role:** Project Model & Solution Generator.
**Language:** Python 3.10+
**Responsibility:**
1.  **Discovery**: Scans the source tree for Module definition files (`*.build.py`).
2.  **Dependency Graph**: Resolves module dependencies (Public/Private/Interface).
3.  **Target Configuration**: Handles Build Targets (Editor, Game, Server).
4.  **Generation**: Generates **`CMakeLists.txt`** files.

### B. SmithHeaderTool (SHT) - The Reflection System
**Role:** Code Analysis & Boilerplate Generation.
**Language:** Python 3 (using `libclang`).
**Responsibility:**
1.  **Parsing**: Parses C++ headers for macros: `ES_CLASS()`, `ES_PROPERTY()`.
2.  **Generation**: Creates `*.gen.h` and `*.gen.cpp` files with TypeInfo validation.

---

## 2. Platforms & CI/CD Pipeline

EngineSmith is designed for **Windows, Linux, macOS, Android, and iOS**.

### Platform Abstraction
SBT handles platform nuances via CMake toolchains.
*   **Windows**: Visual Studio 2022+ (MSVC/ClangCL)
*   **Linux**: GCC/Clang (Ninja Generator)
*   **macOS/iOS**: Xcode generator.
*   **Android**: Gradle invoking CMake with NDK toolchain.

### Quality Assurance (CI/CD)
The build system integrates natively with CI steps:
1.  **Linting**: `sbt.py lint` runs `.clang-format` and `pylint`.
2.  **Static Analysis**: `sbt.py analyze` runs `clang-tidy`.
3.  **Unit Tests**: Automations tests run via a headless engine mode.

---

## 3. Distribution Model

To allow other engines/games to use EngineSmith:
*   **Nuget/Vcpkg Support**: EngineSmith builds can be packaged as artifacts.
*   **Installed Build**: SBT can generate a "Precompiled" SDK version of the engine, separating the engine source from game source for faster iteration.

---

## 4. Technical Design

### The Script Format (`.build.py`)

```python
# Core.build.py
from SmithBuildTool import ModuleRules

class Core(ModuleRules):
    def __init__(self, target):
        self.type = "Library"
        self.public_dependencies = ["System", "Json"]
        if target.platform == "Android":
            self.public_dependencies.append("AndroidRuntime")
```

### The Reflection Macros

```cpp
// Actor.h
#include "Actor.gen.h" 

ES_CLASS()
class ENGINE_API AActor : public UObject {
    GENERATED_BODY()

public:
    ES_PROPERTY(EditAnywhere)
    float Health;
};
```
