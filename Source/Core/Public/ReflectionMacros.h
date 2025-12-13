#pragma once

#ifdef __ES_PARSER__
    #define ES_CLASS(...) [[clang::annotate("ES_CLASS:" #__VA_ARGS__)]]
    #define ES_PROPERTY(...) [[clang::annotate("ES_PROPERTY:" #__VA_ARGS__)]]
    #define ES_FUNCTION(...) [[clang::annotate("ES_FUNCTION:" #__VA_ARGS__)]]
#else
    #define ES_CLASS(...)
    #define ES_PROPERTY(...)
    #define ES_FUNCTION(...)
#endif

// Base Object
#define UObject class
