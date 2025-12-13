# Implementation Plan - Reflection System

## Goal
Implement a robust C++ reflection system using `SmithHeaderTool` (SHT) to parse `ES_CLASS`, `ES_PROPERTY`, and `ES_FUNCTION` macros and generate registration code.

## Current State
- `sht.py`: Entry point, basic command structure.
- `Parser.py`: Hybrid Regex + Clang AST parser. Detects macros via regex and maps to AST nodes by line number.
- `ReflectionMacros.h`: Defines macros (empty or attributes).
- `Core.h`: Test file.

## Tasks

### 1. Parser Refinements
- [x] Add `--include` argument support to `sht.py` and pass to Clang.
- [x] Verify `Core.h` parsing result (ensure all properties and functions are captured with correct types and metadata).
- [x] Handle `__ES_PARSER__` definition in Clang args to ensure consistent parsing.
- [x] Improve error reporting.

### 2. Generator Implementation
- [x] Create `CppGenerator` class structure.
- [x] Generate boilerplate registration code (e.g. `Register_Core()`).
- [x] Generate property reflection data.
- [x] Generate function invocation wrappers (optional/advanced).

### 3. Integration
- [x] Generate files (e.g. `.gen.cpp`) and verify compilation.
- [x] Create Runtime Registry (`ReflectionRegistry`).
- [x] Validate with `ReflectionTest` executable.
- [x] Verify Property Modification via Reflection.

## Phase 3 - Tool Maturity & Engine Agnosticism
- [x] **External Library Support**: Add support for `public_system_libraries` and library search paths in `ModuleRules`.
- [x] **Incremental Reflection**: Update `SmithHeaderTool` to skip parsing unchanged files.
- [x] **Validation**: Verify `SmithBuildTool` works on a purely external project (outside the repo).
- [x] **Robustness**: Improve workspace scanning (e.g. `.sbtignore`).
- [ ] **UI Wizard (Future)**: Create a GUI for integrating EngineSmith into existing engines (Wicked, Lux, Unity/Unreal).


