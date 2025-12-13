import sys
import os
import argparse

# Ensure we can import SmithHeaderTool package
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

try:
    from SmithHeaderTool.Parser import CppParser
except ImportError as e:
    # We might not have created Parser.py yet, or dependency issues
    # Fallback/Print for now
    print(f"Tool initialization warning: {e}")

def main():
    parser = argparse.ArgumentParser(description="SmithHeaderTool - EngineSmith Reflection System")
    parser.add_argument("command", choices=["parse", "generate"], help="Command to execute")
    parser.add_argument("--file", help="File to parse")
    parser.add_argument("--module", help="Module to process")
    parser.add_argument("-I", "--include", action="append", default=[], help="Include paths")
    parser.add_argument("--force", action="store_true", help="Force regeneration even if up to date")
    
    args = parser.parse_args()
    
    if args.command == "parse":
        if not args.file:
            print("Error: --file is required for parse command")
            return
            
        print(f"Parsing {args.file}...")
        try:
            # We will implement this class next
            from SmithHeaderTool.Parser import CppParser
            parser_obj = CppParser()
            data = parser_obj.parse_file(args.file, include_paths=args.include)
            print("Parse Result:", data)
        except Exception as e:
            print(f"Error parsing: {e}")

    elif args.command == "generate":
        if not args.file:
            print("Error: --file is required for generate command")
            return
            
        out_path = args.file.replace(".h", ".gen.cpp")

        # Incremental check
        if not args.force and os.path.exists(out_path):
            src_mtime = os.path.getmtime(args.file)
            dst_mtime = os.path.getmtime(out_path)
            if dst_mtime > src_mtime:
                print(f"Skipping {args.file} (up to date)")
                return

        print(f"I am processing {args.file}...")
        try:
            from SmithHeaderTool.Parser import CppParser
            from SmithHeaderTool.Generator import CppGenerator
            
            # Parse
            parser_obj = CppParser()
            data = parser_obj.parse_file(args.file, include_paths=args.include)
            
            if "error" in data:
                print(f"Error parsing: {data['error']}")
                return

            # Generate
            generator = CppGenerator()
            code = generator.generate_source(data, args.file)
            
            # Output to stdout or file?
            # For now, let's print or save to side-by-side .gen.cpp
            with open(out_path, 'w') as f:
                f.write(code)
            print(f"Generated {out_path}")
            
        except Exception as e:
            print(f"Error generating: {e}")

if __name__ == "__main__":
    main()
