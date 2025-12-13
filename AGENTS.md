# AI Agents Guide

EngineSmith welcomes AI assistance. This guide helps agents (like you) navigate and contribute effectively.

## 🏗️ Build System (SBT)
The project uses `SmithBuildTool` (SBT) to manage CMake and project generation.
*   **Generate Project Files**: `python Tools/SmithBuildTool/sbt.py generate`
*   **Build**: Use CMake or the generated solution files.

## 🔮 Reflection System (SHT)
When modifying C++ headers (`.h` files) that use `ES_CLASS`, `ES_PROPERTY`, or `ES_FUNCTION`:
1.  **Run SHT**: `python Tools/SmithHeaderTool/sht.py generate --file <path_to_header> -I Source/Public`
2.  **Verify**: Ensure `.gen.cpp` files are updated.
3.  **Note**: This is often automated in the build, but manual execution ensures correctness during development.

## ✅ Quality Checks
## ✅ Quality Checks
Before submitting changes or requesting a commit message, **YOU MUST** run the local checks script to ensure everything passes.

### 🚀 Automated Check
Run the following script to execute linting, build, and tests automatically:
*   **Windows PowerShell**: `.\RunLocalChecks.ps1`

### 📋 Manual Checks
1.  **Linting**: `pylint Tools/SmithBuildTool/sbt.py`
2.  **Unit Tests**: `UnitTests.exe` (or `Build/Debug/UnitTests.exe`)
3.  **Compilation**: Code must compile with C++20 on Windows (MSVC) and Linux (Clang/GCC).

## 📂 Key Directories
*   `Source/`: C++ Source code.
*   `Tools/`: Python build and reflection tools.
*   `Docs/`: Architecture documentation.
*   `Build/`: Artifacts (ignored by git).

## 📝 Coding Standards
*   Use **C++20**.
*   Follow strict typing and const-correctness.
*   See [CODING_STANDARDS.md](CODING_STANDARDS.md) for more details.