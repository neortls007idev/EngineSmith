#pragma once

#include <string>
#include <vector>
#include <functional>
#include <unordered_map>
#include <any>

namespace Reflection {

    struct PropertyInfo {
        std::string Name;
        std::string TypeName;
        size_t Offset; // We might want to store pointer-to-member or offset
        std::string Metadata;
        
        // Type-erased accessors
        std::function<void(void*, std::any)> Set;
        std::function<std::any(void*)> Get;
    };

    struct FunctionInfo {
        std::string Name;
        bool IsStatic;
        std::string Metadata;
        
        // Type-erased invoker
        std::function<std::any(void* instance, const std::vector<std::any>& args)> Invoke;
    };

    class Class {
    public:
        Class(const std::string& InName, const std::string& InMetadata) 
            : Name(InName), Metadata(InMetadata) {}

        const std::string& GetName() const { return Name; }

        // Template for property to verify types if we want, or just generic storage
        template<typename ClassType, typename MemberType>
        void AddProperty(const char* PropName, const char* TypeName, MemberType ClassType::* Ptr, const char* Meta) {
            // In a real system we'd treat Ptr to get offset or store it for validation
            PropertyInfo Info;
            Info.Name = PropName;
            Info.TypeName = TypeName;
            Info.Metadata = Meta;
            
            // Calculate offset (Undefined Behavior strictly speaking, but common in reflection engines)
            // We assume linear address space and simple object layout
            Info.Offset = (size_t) &(((ClassType*)nullptr)->*Ptr);
            
            // Generate Set/Get helpers
            Info.Set = [Ptr](void* instance, std::any value) {
                if (!instance) return;
                try {
                    ((ClassType*)instance)->*Ptr = std::any_cast<MemberType>(value);
                } catch(const std::bad_any_cast& e) {
                   // In a real engine we'd handle error or type conversion
                }
            };
            
            Info.Get = [Ptr](void* instance) -> std::any {
                if (!instance) return {};
                return ((ClassType*)instance)->*Ptr;
            };

            Properties.push_back(Info);
        }

        template<typename ReturnType, typename... Args>
        void AddFunction(const char* FuncName, ReturnType(*Ptr)(Args...), bool IsStatic, const char* Meta) {
             FunctionInfo Info;
             Info.Name = FuncName;
             Info.IsStatic = IsStatic;
             Info.Metadata = Meta;
             
             // Generic Invoker for Static Function
             Info.Invoke = [Ptr](void* instance, const std::vector<std::any>& args) -> std::any {
                 if (args.size() != sizeof...(Args)) return {};
                 
                 return [=]<size_t... Is>(std::index_sequence<Is...>) {
                     if constexpr (std::is_void_v<ReturnType>) {
                         Ptr(std::any_cast<Args>(args[Is])...);
                         return std::any{};
                     } else {
                         return std::any(Ptr(std::any_cast<Args>(args[Is])...));
                     }
                 }(std::make_index_sequence<sizeof...(Args)>{});
             };
             
             Functions.push_back(Info);
        }

        // Handle member functions
        template<typename ClassType, typename ReturnType, typename... Args>
        void AddFunction(const char* FuncName, ReturnType(ClassType::*Ptr)(Args...), bool IsStatic, const char* Meta) {
             FunctionInfo Info;
             Info.Name = FuncName;
             Info.IsStatic = IsStatic;
             Info.Metadata = Meta;
             
             // Generic Invoker for Member Function
             Info.Invoke = [Ptr](void* instance, const std::vector<std::any>& args) -> std::any {
                 if (!instance) return {};
                 if (args.size() != sizeof...(Args)) return {};

                 return [=]<size_t... Is>(std::index_sequence<Is...>) {
                     if constexpr (std::is_void_v<ReturnType>) {
                         (((ClassType*)instance)->*Ptr)(std::any_cast<Args>(args[Is])...);
                         return std::any{};
                     } else {
                         return std::any((((ClassType*)instance)->*Ptr)(std::any_cast<Args>(args[Is])...));
                     }
                 }(std::make_index_sequence<sizeof...(Args)>{});
             };

             Functions.push_back(Info);
        }
    
        const std::vector<PropertyInfo>& GetProperties() const { return Properties; }
        const std::vector<FunctionInfo>& GetFunctions() const { return Functions; }

    private:
        std::string Name;
        std::string Metadata;
        std::vector<PropertyInfo> Properties;
        std::vector<FunctionInfo> Functions;
    };

    // Registry Access
    Class* CreateClass(const char* Name, const char* Metadata);
    Class* FindClass(const char* Name);
    
    // Internal Registry
    class Registry {
    public:
        static Registry& Get();
        Class* RegisterClass(const std::string& Name, const std::string& Metadata);
        Class* GetClass(const std::string& Name);
        
    private:
        std::unordered_map<std::string, Class*> Classes;
    };

}
