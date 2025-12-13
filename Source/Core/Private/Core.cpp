#include "Core.h"
#include <iostream>

void Core::Log(const char* msg) {
    std::cout << "[Core::Log] " << msg << std::endl;
}
