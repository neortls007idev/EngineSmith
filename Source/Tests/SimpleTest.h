#pragma once

#include <iostream>
#include <vector>
#include <functional>
#include <string>

namespace SimpleTest {

    struct TestInfo {
        std::string Name;
        std::function<void()> Func;
    };

    inline std::vector<TestInfo>& GetTests() {
        static std::vector<TestInfo> Tests;
        return Tests;
    }

    struct AutoRegister {
        AutoRegister(const std::string& Name, std::function<void()> Func) {
            GetTests().push_back({Name, Func});
        }
    };

    inline int RunAllTests() {
        int Passed = 0;
        int Failed = 0;

        std::cout << "[SimpleTest] Running " << GetTests().size() << " tests..." << std::endl;

        for (const auto& Test : GetTests()) {
            std::cout << "  [RUN] " << Test.Name << "... ";
            try {
                Test.Func();
                std::cout << "PASS" << std::endl;
                Passed++;
            } catch (const std::exception& e) {
                std::cout << "FAIL (" << e.what() << ")" << std::endl;
                Failed++;
            } catch (...) {
                std::cout << "FAIL (Unknown)" << std::endl;
                Failed++;
            }
        }

        std::cout << "[SimpleTest] Result: " << Passed << " Passed, " << Failed << " Failed." << std::endl;
        return Failed > 0 ? 1 : 0;
    }

    class TestFailure : public std::runtime_error {
    public:
        TestFailure(const char* msg) : std::runtime_error(msg) {}
    };

    inline void Assert(bool Condition, const char* Msg) {
        if (!Condition) throw TestFailure(Msg);
    }
}

#define TEST_CASE(Name) \
    void TestFunc_##Name(); \
    SimpleTest::AutoRegister Register_##Name(#Name, TestFunc_##Name); \
    void TestFunc_##Name()

#define REQUIRE(Condition) SimpleTest::Assert(Condition, #Condition)
