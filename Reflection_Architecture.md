
# SmithHeaderTool (SHT) & Reflection Architecture

EngineSmith uses a custom reflection system powered by `SmithHeaderTool` (SHT). It parses C++ headers for specific macros (`ES_CLASS`, `ES_PROPERTY`, `ES_FUNCTION`) and generates registration code to expose these types at runtime.

## Core Macros

These macros are defined in `Core/Public/ReflectionMacros.h`. They annotate the C++ code but do not modify it (unless `__ES_PARSER__` is defined).

*   `ES_CLASS(...)`: Marks a class for reflection.
*   `ES_PROPERTY(...)`: Marks a member variable for reflection. Support metadata like `EditAnywhere` or `BlueprintReadWrite`.
*   `ES_FUNCTION(...)`: Marks a member function for reflection.

## Architecture

1.  **Parsing**: SHT uses `libclang` (via `python-clang`) to parse the C++ AST.
    *   It pre-scans for macros using Regex to associate line-numbers with metadata.
    *   It traverses the Clang AST to find class, field, and method declarations matching the macro positions.
2.  **Code Generation**:
    *   SHT generates a `.gen.cpp` file for each processed header.
    *   This file contains a global registration function (e.g., `Register_Class_MyClass`) that calls into the runtime `Reflection::CreateClass` API.
3.  **Runtime**:
    *   The generated functions populate the Reflection Registry.
    *   The registration is typically triggered at engine startup.

## Usage

SHT is a Python-based CLI tool.

```bash
# General Usage
python Tools/SmithHeaderTool/sht.py <command> [options]

# Parse a file and print JSON
python Tools/SmithHeaderTool/sht.py parse --file Source/Core/Public/Core.h

# Generate C++ registration code
python Tools/SmithHeaderTool/sht.py generate --file Source/Core/Public/Core.h
```

## Tool Structure

*   `sht.py`: Main CLI entry point.
*   `Parser.py`: Handles Clang AST traversal and macro correlation.
*   `Generator.py`: Produces C++ registration code from parsed data.
