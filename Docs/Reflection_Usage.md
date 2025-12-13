# EngineSmith Reflection System

## Overview
EngineSmith uses a custom reflection system powered by `SmithHeaderTool` (SHT). It parses `ES_CLASS`, `ES_PROPERTY`, and `ES_FUNCTION` macros to generate runtime reflection data.

## Features
- **Automatic Registration**: Classes are automatically registered at startup.
- **Property Reflection**: Inspect and modify properties generically using type extraction (`std::any`).
- **Function Reflection**: Invoke functions dynamically by name with argument unpacking.
- **Metadata**: Attach string metadata to properties and functions.

## Usage

### 1. Define a Class
Use `ES_CLASS()`, `ES_PROPERTY()`, and `ES_FUNCTION()` macros in your header.

```cpp
#include "ReflectionMacros.h"
#include "Core.h" // For UObject

ES_CLASS()
class MyComponent : public UObject {
public:
    ES_PROPERTY(EditAnywhere)
    float Speed;
    
    ES_FUNCTION(BlueprintCallable)
    void SetSpeed(float NewSpeed);
};
```

### 2. Run the Tool
Run `sht.py` to generate the registration code.

```bash
python Tools/SmithHeaderTool/sht.py generate --file Source/MyComponent.h -I Source/Public
```

This generates `Source/MyComponent.gen.cpp`.

### 3. Usage at Runtime

```cpp
#include "Reflection/ReflectionRegistry.h"

// Get Class
Reflection::Class* ClassObj = Reflection::FindClass("MyComponent");

// Set Property
MyComponent* Comp = ...;
for (const auto& prop : ClassObj->GetProperties()) {
    if (prop.Name == "Speed") {
        prop.Set(Comp, 50.0f);
    }
}

// Invoke Function
for (const auto& func : ClassObj->GetFunctions()) {
    if (func.Name == "SetSpeed") {
        func.Invoke(Comp, { std::any(100.0f) });
    }
}
```

## Architecture
- **Parser**: Hybrid Regex/Clang-AST parser.
- **Registry**: Singleton `Reflection::Registry` stores class metadata.
- **Type Erasure**: Uses `std::any` and templates to bridge runtime values with compile-time types.
