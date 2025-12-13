#pragma once

#include "ReflectionMacros.h"
#include <string>

ES_CLASS()
class Core : public UObject {
public:
    ES_FUNCTION(BlueprintCallable)
    static void Log(const char* msg);
    
    ES_PROPERTY(EditAnywhere)
    int LogLevel;
    
    ES_PROPERTY(BlueprintReadWrite)
    std::string AppName;
};
