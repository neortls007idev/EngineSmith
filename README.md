# EngineSmith

EngineSmith is a modern, cross-platform game engine foundation designed for high-performance applications. It features a custom build toolchain (`SmithBuildTool`) and a robust reflection system (`SmithHeaderTool`), enabling a workflow similar to Unreal Engine but with a lightweight Python/CMake core.

## 🚀 Features

*   **SmithBuildTool (SBT)**: A Python-based build manager that generates native project files (Visual Studio, Xcode, Makefiles, etc.) via CMake.
*   **Cross-Platform Architecture**: Designed for Windows, Linux, macOS, Android, and iOS.
*   **Modular Design**: Everything is a module. Explicit dependency graphs ensure clean architecture.
*   **Modern C++**: Built on C++20.

## 🛠️ Prerequisites

*   **Python 3.10+** (Required for build tools)
*   **CMake 3.20+**
*   **Compiler**: MSVC (Windows), Clang, or GCC (Linux/Mac) with C++20 support.

## 📦 Getting Started

### 1. Generate Project Files
EngineSmith uses `SmithBuildTool` to generate solution files. Run the following command in the root directory:

```bash
# Windows / Linux / macOS
python Tools/SmithBuildTool/sbt.py generate
```

This will produce a `CMakeLists.txt` and generated modular configuration.

### 2. Build the Project
You can build using the generated solution file (e.g., `EngineSmith.sln` on Windows) or use CMake directly:

```bash
cmake -S . -B Build
cmake --build Build --config Debug
```

## 🏗️ Creating a New Module

Modules are defined by `.build.py` files. To create a new module (e.g. `MyGameplay`):

1.  Create `Source/MyGameplay/MyGameplay.build.py`:
    ```python
    from SmithBuildTool import ModuleRules, ModuleType

    class MyGameplay(ModuleRules):
        def __init__(self, target):
            super().__init__(target)
            self.type = ModuleType.Library # or Executable
            self.public_dependencies = ["Core", "Renderer"]
            self.public_include_paths.append("Public")
            self.private_include_paths.append("Private")
    ```
2.  Add your C++ source in `Source/MyGameplay/Private` and headers in `Source/MyGameplay/Public`.
3.  Run `python Tools/SmithBuildTool/sbt.py generate` to update the project files.

## 📄 Documentation

*   **[Detailed Documentation Site](https://neortls007idev.github.io/EngineSmith/)** (Architecture, Guides, API)
*   [Build System Architecture](Docs/BuildTool_Architecture.md)
*   [Reflection System Architecture](Docs/Reflection_Architecture.md)
*   [Reflection System Usage](Docs/Reflection_Usage.md)

## 🤝 Contributing

We welcome contributions! Please ensure you:
1.  Run the linter (`pylint Tools/SmithBuildTool/sbt.py`) before committing.
2.  Add unit tests for new functionality.
