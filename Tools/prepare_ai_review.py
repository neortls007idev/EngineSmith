
import os
import argparse

def main():
    parser = argparse.ArgumentParser(description="Gather files for AI code review")
    parser.add_argument("--files", nargs='+', help="List of files to review")
    args = parser.parse_args()

    print("AI Code Review Prompt")
    print("=====================")
    print("Please review the following code changes for bugs, style, and performance issues.\n")

    if args.files:
        files = args.files
    else:
        # Default to recently modified files if git is available (simulated here)
        # For now, we list core files
        files = [
            "Source/Core/Public/Reflection/ReflectionRegistry.h",
            "Source/Core/Private/Reflection/ReflectionRegistry.cpp",
            "Source/Core/Public/Core.h",
            "Tools/SmithHeaderTool/sht.py",
            "Tools/SmithHeaderTool/SmithHeaderTool/Parser.py"
        ]

    for fpath in files:
        if os.path.exists(fpath):
            print(f"\n--- FILE: {fpath} ---")
            print("```cpp")
            try:
                with open(fpath, 'r') as f:
                    print(f.read())
            except Exception as e:
                print(f"Error reading {fpath}: {e}")
            print("```")
        else:
            print(f"File not found: {fpath}")

if __name__ == "__main__":
    main()
