#include "Reflection/ReflectionRegistry.h"

namespace Reflection {

    Registry& Registry::Get() {
        static Registry Instance;
        return Instance;
    }

    Class* Registry::RegisterClass(const std::string& Name, const std::string& Metadata) {
        if (Classes.find(Name) != Classes.end()) {
            return Classes[Name];
        }
        Class* NewClass = new Class(Name, Metadata);
        Classes[Name] = NewClass;
        return NewClass;
    }

    Class* Registry::GetClass(const std::string& Name) {
        if (Classes.find(Name) != Classes.end()) {
            return Classes[Name];
        }
        return nullptr;
    }

    Class* CreateClass(const char* Name, const char* Metadata) {
        return Registry::Get().RegisterClass(Name, Metadata);
    }

    Class* FindClass(const char* Name) {
        return Registry::Get().GetClass(Name);
    }
}
