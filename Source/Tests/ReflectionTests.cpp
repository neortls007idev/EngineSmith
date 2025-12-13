#include "SimpleTest.h"
#include "Reflection/ReflectionRegistry.h"
#include "Core.h"
#include <iostream>

// Ensure Core is registered
// In a real build, we'd link Core.gen.o. 
// For this test file to compile standalone, we might need to ensure header visibility.

TEST_CASE(Reflection_Registry_FindClass) {
    Reflection::Class* CoreClass = Reflection::FindClass("Core");
    REQUIRE(CoreClass != nullptr);
    REQUIRE(CoreClass->GetName() == "Core");
}

TEST_CASE(Reflection_Property_GetSet_Int) {
    Reflection::Class* CoreClass = Reflection::FindClass("Core");
    REQUIRE(CoreClass != nullptr);

    Core MyCore;
    MyCore.LogLevel = 10;

    bool found = false;
    for (const auto& prop : CoreClass->GetProperties()) {
        if (prop.Name == "LogLevel") {
            found = true;
            
            // Test Get
            std::any val = prop.Get(&MyCore);
            REQUIRE(std::any_cast<int>(val) == 10);
            
            // Test Set
            prop.Set(&MyCore, 42);
            REQUIRE(MyCore.LogLevel == 42);
        }
    }
    REQUIRE(found);
}

TEST_CASE(Reflection_Property_GetSet_String) {
    Reflection::Class* CoreClass = Reflection::FindClass("Core");
    REQUIRE(CoreClass != nullptr);

    Core MyCore;
    MyCore.AppName = "TestApp";

    bool found = false;
    for (const auto& prop : CoreClass->GetProperties()) {
        if (prop.Name == "AppName") {
            found = true;
            
            // Test Set
            prop.Set(&MyCore, std::string("ChangedApp"));
            REQUIRE(MyCore.AppName == "ChangedApp");
            
            // Test Get
            std::any val = prop.Get(&MyCore);
            REQUIRE(std::any_cast<std::string>(val) == "ChangedApp");
        }
    }
    REQUIRE(found);
}

TEST_CASE(Reflection_Function_Invoke_Static) {
    Reflection::Class* CoreClass = Reflection::FindClass("Core");
    REQUIRE(CoreClass != nullptr);

    bool found = false;
    for (const auto& func : CoreClass->GetFunctions()) {
        if (func.Name == "Log") {
            found = true;
            REQUIRE(func.Invoke != nullptr);
            
            // We can't easily verify side effects of Log ("cout") here without capturing stdout,
            // but we can ensure it doesn't crash.
            try {
                 func.Invoke(nullptr, { std::any("Test Message") });
            } catch(...) {
                REQUIRE(false); // Should not throw
            }
        }
    }
    REQUIRE(found);
}
