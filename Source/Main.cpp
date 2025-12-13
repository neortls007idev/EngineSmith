#include <iostream>
#include "Reflection/ReflectionRegistry.h"
#include "Core.h"

int main() {
    std::cout << "Starting Reflection Test..." << std::endl;

    // Access Registry
    Reflection::Class* CoreClass = Reflection::Registry::Get().GetClass("Core");
    
    if (CoreClass) {
        std::cout << "Found Class: " << CoreClass->GetName() << std::endl;
        
        std::cout << "- Properties:" << std::endl;
        for (const auto& prop : CoreClass->GetProperties()) {
            std::cout << "  * " << prop.Name << " (" << prop.TypeName << ") [" << prop.Metadata << "]" << std::endl;
        }

        std::cout << "- Functions:" << std::endl;
        for (const auto& func : CoreClass->GetFunctions()) {
             std::cout << "  * " << func.Name << " " << (func.IsStatic ? "(Static)" : "") << " [" << func.Metadata << "]" << std::endl;
        }

        // Test Property Modification
        std::cout << "\nTesting Property Modification..." << std::endl;
        Core MyCore;
        MyCore.LogLevel = 0;
        std::cout << "Original LogLevel: " << MyCore.LogLevel << std::endl;

        // Find LogLevel and AppName property
        for (const auto& prop : CoreClass->GetProperties()) {
            if (prop.Name == "LogLevel") {
                // Set using generic setter
                prop.Set(&MyCore, 99);
                std::cout << "Set LogLevel via Generic Set to 99." << std::endl;
                
                // Get using generic getter
                std::any val = prop.Get(&MyCore);
                try {
                    int intVal = std::any_cast<int>(val);
                     std::cout << "Get LogLevel via Generic Get: " << intVal << std::endl;
                } catch(...) {
                    std::cout << "Failed to cast LogLevel" << std::endl;
                }
            }
            if (prop.Name == "AppName") {
                prop.Set(&MyCore, std::string("EngineSmith"));
                 std::cout << "Set AppName via Generic Set to 'EngineSmith'." << std::endl;
                 
                std::any val = prop.Get(&MyCore);
                 try {
                     std::string sVal = std::any_cast<std::string>(val);
                      std::cout << "Get AppName via Generic Get: " << sVal << std::endl;
                 } catch(...) {
                     std::cout << "Failed to cast AppName" << std::endl;
                 }
            }
        }
        
        if (MyCore.LogLevel == 99 && MyCore.AppName == "EngineSmith") {
            std::cout << "Generic Property Check Passed!" << std::endl;
        } else {
            std::cout << "Generic Property Check FAILED!" << std::endl;
        }

        // Test Function Invocation
        std::cout << "\nTesting Function Invocation..." << std::endl;
        for (const auto& func : CoreClass->GetFunctions()) {
            if (func.Name == "Log") {
                // Log(const char* msg)
                const char* msg = "Hello from Reflection Invoke!";
                try {
                    func.Invoke(nullptr, { std::any(msg) });
                    std::cout << "Invoke Log successfully." << std::endl;
                } catch(const std::exception& e) {
                     std::cout << "Invoke Failed: " << e.what() << std::endl;
                }
            }
        }

    } else {
        std::cout << "Error: Core class not registered!" << std::endl;
        return 1;
    }

    std::cout << "Reflection Test Passed!" << std::endl;
    return 0;
}
