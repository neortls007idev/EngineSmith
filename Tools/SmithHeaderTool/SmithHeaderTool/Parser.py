import sys
import os
import re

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
            
        # Pre-process: Find macros via Regex to map line numbers to metadata
        # Dictionary mapping LineNumber -> MetadataString
        self.class_macros = {} 
        self.prop_macros = {}
        
        try:
            with open(file_path, 'r') as f:
                content = f.readlines()
                
            # Regex for ES_CLASS(Args...)
            # We catch the line number where it ends, usually class is on next line or same line
            class_regex = re.compile(r'ES_CLASS\s*\((.*?)\)')
            prop_regex = re.compile(r'ES_PROPERTY\s*\((.*?)\)')
            
            for i, line in enumerate(content):
                line_num = i + 1
                
                # Check Class
                match = class_regex.search(line)
                if match:
                    # Store metadata. We map line_num to it. 
                    # The class decl might be on this line or next. 
                    # We'll allow fuzzy matching (within 1-2 lines).
                    self.class_macros[line_num] = match.group(1)
                    
                # Check Property
                match = prop_regex.search(line)
                if match:
                    self.prop_macros[line_num] = match.group(1)
                    
        except Exception as e:
            print(f"Error reading file {file_path}: {e}")
            return {"error": str(e)}

        index = clang.cindex.Index.create()
        print(f"Clang processing: {file_path}")
        self.current_file = os.path.abspath(file_path).replace("\\", "/") # Normalize for comparison
        # libclang often uses / on windows or matches however input was given.
        # But node.location.file.name usually returns absolute paths.
        
        # We need to compile the file to parse it correctly. 
        # In a real scenario, we'd pass include paths and definitions here.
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
            # ... (Existing filter logic usually good, but we can rely on is_target_file check more)
            
            # Detect Class
            if node.kind == clang.cindex.CursorKind.CLASS_DECL:
                 # Check if the node belongs to the file we are parsing (ignoring system headers)
                 is_target_file = False
                 if node.location.file:
                     node_path = node.location.file.name.replace("\\", "/")
                     if node_path.endswith(self.current_file) or self.current_file.endswith(node_path):
                         is_target_file = True
                     if not is_target_file:
                         try:
                             if os.path.samefile(node_path, self.current_file):
                                 is_target_file = True
                         except:
                             pass
                 
                 if is_target_file:
                     # Check if we have an ES_CLASS macro nearby (on search line or prev line)
                     # node.location.line is the start of 'class Name'
                     
                     metadata = None
                     # Check line, line-1, line-2
                     for offset in [0, -1, -2]:
                         check_line = node.location.line + offset
                         if check_line in self.class_macros:
                             metadata = self.class_macros[check_line]
                             break
                             
                     if metadata is not None:
                         class_info = {
                             "name": node.spelling,
                             "properties": [],
                             "metadata": metadata
                         }
                     
                         # Detect Properties
                         for child in node.get_children():
                             if child.kind == clang.cindex.CursorKind.FIELD_DECL:
                                 # Check property macro nearby
                                 prop_meta = None
                                 for offset in [0, -1, -2]:
                                     check_line = child.location.line + offset
                                     if check_line in self.prop_macros:
                                         prop_meta = self.prop_macros[check_line]
                                         break
                                 
                                 if prop_meta is not None:
                                     prop_info = {
                                         "name": child.spelling,
                                         "type": child.type.spelling,
                                         "metadata": prop_meta
                                     }
                                     class_info["properties"].append(prop_info)
                     
                         results["classes"].append(class_info)

            # Recurse
            for child in node.get_children():
                self._visit_node(child, results)
                
        except ValueError as e:
            print(f"Error visiting node: {e}")
