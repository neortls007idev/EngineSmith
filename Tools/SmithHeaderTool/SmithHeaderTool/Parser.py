import sys
import os

# Try to import clang
try:
    import clang.cindex
except ImportError:
    clang = None

class CppParser:
    def __init__(self):
        if not 'clang.cindex' in sys.modules:
            print("Warning: clang.cindex not found. Please install 'libclang' or 'clang' pip package.")
            self.has_clang = False
        else:
            self.has_clang = True
            # Optimization: Allow setting libclang path via env var if needed
            # clang.cindex.Config.set_library_path(...)

    def parse_file(self, file_path: str):
        if not self.has_clang:
            return {"error": "Clang not installed"}
            
        index = clang.cindex.Index.create()
        print(f"Clang processing: {file_path}")
        self.current_file = os.path.abspath(file_path).replace("\\", "/") # Normalize for comparison
        # libclang often uses / on windows or matches however input was given.
        # But node.location.file.name usually returns absolute paths.
        
        # We need to compile the file to parse it correctly. 
        # In a real scenario, we'd pass include paths and definitions here.
        args = ['-x', 'c++', '-std=c++20']
        
        tu = index.parse(file_path, args=args)
        
        results = {
            "classes": [],
            "enums": []
        }
        
        self._visit_node(tu.cursor, results)
        return results

    def _visit_node(self, node, results):
        try:
            # Filter: Only process nodes from the main file being parsed
            # Clang parses includes recursively, we don't want to reflect on std::string or system types
            if node.location.file is None or node.location.file.name != self.current_file:
                # Still recurse because our class might be inside a namespace defined elsewhere (less likely for main file but safe to recurse)
                # Actually, usually traversing children of an include is not what we want.
                # But sometimes namespaces span files. 
                # For now, if the node itself is not in the file, we might skip it if it's a declaration.
                pass

            # Detect Class
            if node.kind == clang.cindex.CursorKind.CLASS_DECL:
                 # Check if the node belongs to the file we are parsing (ignoring system headers)
                 # We use a loose check because Clang might return full paths while inputs are relative.
                 is_target_file = False
                 if node.location.file:
                     node_path = node.location.file.name.replace("\\", "/")
                     if node_path.endswith(self.current_file) or self.current_file.endswith(node_path):
                         is_target_file = True
                     # Also try absolute path comparison if above fails
                     if not is_target_file:
                         try:
                             if os.path.samefile(node_path, self.current_file):
                                 is_target_file = True
                         except:
                             pass
                 
                 if is_target_file:
                     # Check if this class uses ES_CLASS
                     # ...
                     
                     class_info = {
                         "name": node.spelling,
                         "properties": [],
                         "base_classes": []
                     }
                 
                     # Detect Properties
                     for child in node.get_children():
                         if child.kind == clang.cindex.CursorKind.FIELD_DECL:
                             # In robust version: Check for ES_PROPERTY macro expansion location preceding this field
                             prop_info = {
                                 "name": child.spelling,
                                 "type": child.type.spelling
                             }
                             class_info["properties"].append(prop_info)
                 
                     results["classes"].append(class_info)

            # Recurse
            for child in node.get_children():
                self._visit_node(child, results)
                
        except ValueError as e:
            print(f"Error visiting node: {e}")
