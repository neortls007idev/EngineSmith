import os
import sys
import importlib.util
import inspect
from typing import Dict, Type, List
from .Rules import ModuleRules, TargetRules

class Workspace:
    def __init__(self, root_path: str):
        self.root_path = root_path
        # Map module name -> Module Class
        self.modules: Dict[str, Type[ModuleRules]] = {} 
        # Map module name -> Absolute path to directory containing build.py
        self.module_paths: Dict[str, str] = {} 
        
        # Map target name -> Target Class
        self.targets: Dict[str, Type[TargetRules]] = {}

    def discover(self):
        """Scans the source directory for .build.py and .target.py files."""
        print(f"Scanning workspace at {self.root_path}...")
        
        tools_path = os.path.join(self.root_path, "Tools")
        
        for root, dirs, files in os.walk(self.root_path):
            # Skip build/intermediate dirs
            if ".git" in dirs: dirs.remove(".git")
            if "Intermediate" in dirs: dirs.remove("Intermediate")
            if "Binaries" in dirs: dirs.remove("Binaries")
            if "Build" in dirs: dirs.remove("Build")
            
            # Skip Tools directory to avoid parsing the tool itself as a module
            # (unless we decide tools can update themselves later)
            if root.startswith(tools_path):
                continue
                
            for file in files:
                if file.endswith(".build.py"):
                    self._load_script(os.path.join(root, file), is_module=True)
                elif file.endswith(".target.py"):
                    self._load_script(os.path.join(root, file), is_module=False)

    def _load_script(self, path: str, is_module: bool):
        module_name = os.path.basename(path).replace(".build.py", "").replace(".target.py", "")
        spec = importlib.util.spec_from_file_location(module_name, path)
        if not spec or not spec.loader:
            print(f"Failed to load spec for {path}")
            return
            
        py_module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = py_module
        try:
            spec.loader.exec_module(py_module)
        except Exception as e:
            print(f"Error executing script {path}: {e}")
            return

        # Find the Rule class in the loaded module
        found = False
        for name, obj in inspect.getmembers(py_module):
            if inspect.isclass(obj):
                # Check directly by name or inheritance might be tricky with reloads
                # For now, simplistic: if it inherits ModuleRules and name matches file
                if is_module and issubclass(obj, ModuleRules) and obj is not ModuleRules:
                    self.modules[name] = obj
                    self.module_paths[name] = os.path.dirname(path)
                    print(f"Found Module: {name} at {self.module_paths[name]}")
                    found = True
                elif not is_module and issubclass(obj, TargetRules) and obj is not TargetRules:
                    self.targets[name] = obj
                    print(f"Found Target: {name}")
                    found = True
        
        if not found:
            print(f"Warning: No valid rule class found in {path}")
