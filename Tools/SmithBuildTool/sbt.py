"""
SmithBuildTool entry point.
"""
import sys
import os
import argparse

# Ensure we can import SmithBuildTool package
current_dir = os.path.dirname(os.path.abspath(__file__))
# Just to be safe if invoked oddly, but usually current_dir is enough if package is inside
parent_dir = os.path.dirname(current_dir)
if current_dir not in sys.path:
    sys.path.append(current_dir)

# Also add the Tool root so we can do "from SmithBuildTool import ..."
# Actually since this file is inside Tools/SmithBuildTool, and the package is
# Tools/SmithBuildTool/SmithBuildTool
# We need to make sure 'SmithBuildTool' is importable.
# If I am running `python Tools/SmithBuildTool/sbt.py`, `sys.path[0]` is `Tools/SmithBuildTool`.
# So `import SmithBuildTool` works if `SmithBuildTool` folder is in `Tools/SmithBuildTool`.
# Which it is.

try:
    from SmithBuildTool import Workspace, CMakeGenerator
except ImportError as e:
    print(f"Error importing SmithBuildTool: {e}")
    print(f"sys.path: {sys.path}")
    sys.exit(1)

def main():
    """
    Main entry point for the build tool.
    """
    parser = argparse.ArgumentParser(description="SmithBuildTool - EngineSmith Build System")
    parser.add_argument("command", choices=["generate", "build", "clean"],
                        help="Command to execute")
    parser.add_argument("--root", default=os.getcwd(), help="Root directory of the project")
    parser.add_argument("--platform", default="Windows",
                        help="Target platform (Windows, Linux, Mac, Android, iOS)")

    args = parser.parse_args()

    if args.command == "generate":
        print(f"Initializing Workspace for {args.platform}...")
        root_path = os.path.abspath(args.root)
        workspace = Workspace(root_path)
        workspace.discover()

        print(f"Discovered {len(workspace.modules)} modules.")

        print("Generating Project Files...")
        generator = CMakeGenerator(workspace)
        generator.generate(root_path, platform=args.platform)

    elif args.command == "build":
        print("Build command not implemented yet. Use CMake to build.")

    elif args.command == "clean":
        print("Clean command not implemented yet.")

if __name__ == "__main__":
    main()
