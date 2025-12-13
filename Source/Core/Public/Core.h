#pragma once

// Mocking macros for parser testing since we don't have a specific header for them yet
#define ES_CLASS(...)
#define ES_PROPERTY(...)
#define UObject class

#include <string>

ES_CLASS()
class Core : public UObject {
public:
    static void Log(const char* msg);
    
    ES_PROPERTY(EditAnywhere)
    int LogLevel;
    
    ES_PROPERTY(BlueprintReadWrite)
    std::string AppName;
};
