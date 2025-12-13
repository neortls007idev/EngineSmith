import os
from typing import List, Dict, Set
from .Workspace import Workspace
from .Rules import ModuleRules, ModuleType

class CMakeGenerator:
    def __init__(self, workspace: Workspace):
        self.workspace = workspace
        self.generated_modules: Set[str] = set()

    def generate(self, output_path: str, platform: str = "Windows"):
        """Generates the root CMakeLists.txt and module definitions."""
        
        # 1. Generate Root CMakeLists.txt
        root_cmake_content = self._generate_root_cmake(platform)
        
        # 2. Add subdirectories for all discovered modules
        # We need to sort them or just add them all; CMake resolves order via link dependency usually,
        # but defining targets order doesn't strictly matter if we link by name.
        # However, we must ensure source groups are created.
        
        # For simplicity, we'll write one massive CMakeLists per "Source" root or separate ones?
        # A clearer approach: Generate a CMakeLists.txt in the root that adds subdirectories,
        # OR just include all logic in one file if the project is small.
        # Unreal generates NMake glue. We want real CMake.
        # Let's generate a "CMakeMods.txt" in the Intermediate folder and include it.
        
        modules_cmake = ""
        
        # Sort modules by dependency order (topological sort) is safer for some rigid cmake generators,
        # but modern CMake implies targets can be defined anywhere.
        
        for module_name, module_class in self.workspace.modules.items():
            modules_cmake += self._generate_module_cmake(module_name, module_class)

        root_cmake_content += "\n# --- Generated Modules ---\n"
        root_cmake_content += modules_cmake
        
        with open(os.path.join(output_path, "CMakeLists.txt"), "w") as f:
            f.write(root_cmake_content)
            
        print(f"Generated CMakeLists.txt at {output_path}")

    def _generate_root_cmake(self, platform: str) -> str:
        cmake_header = """cmake_minimum_required(VERSION 3.20)
project(EngineSmith)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
"""
        if platform == "Android":
             cmake_header += "\nset(CMAKE_SYSTEM_NAME Android)\n"
        elif platform == "iOS":
             cmake_header += "\nset(CMAKE_SYSTEM_NAME iOS)\n"
        
        cmake_header += """
# Output directories
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/Binaries)
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/Binaries)
set(CMAKE_ARCHIVE_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/Intermediate)

# Helper macro for standard settings
macro(setup_smith_module name)
    target_compile_features(${name} PUBLIC cxx_std_20)
    # Turn on all warnings, treat as errors (optional, kept loose for now)
    if(MSVC)
        target_compile_options(${name} PRIVATE /W3 /MP)
    else()
        target_compile_options(${name} PRIVATE -Wall -Wextra)
    endif()
endmacro()
"""
        return cmake_header

    def _generate_module_cmake(self, module_name: str, module_class: type) -> str:
        # Instantiate the rules to get configuration
        # dependency on 'Target' is missing here, we pass None for now or a dummy target
        rules = module_class(target=None)
        
        module_path = self.workspace.module_paths[module_name]
        
        # Find sources
        sources = self._find_sources(module_path)
        source_list_str = "\n    ".join([f'"{s.replace(os.sep, "/")}"' for s in sources])
        
        out = f"\n# Module: {module_name}\n"
        
        # Library type
        lib_type = "SHARED" if rules.type == ModuleType.Library else "EXECUTABLE"
        if rules.type == ModuleType.Executable:
            out += f"add_executable({module_name}\n    {source_list_str}\n)\n"
        elif rules.type == ModuleType.Interface:
             out += f"add_library({module_name} INTERFACE)\n"
        else:
            out += f"add_library({module_name} SHARED\n    {source_list_str}\n)\n"
            
        # Includes
        # Resolving relative paths to absolute for CMake
        public_incs = [os.path.join(module_path, p).replace("\\", "/") for p in rules.public_include_paths]
        private_incs = [os.path.join(module_path, p).replace("\\", "/") for p in rules.private_include_paths]
        
        # Always include the module root and Private/Public folders if they exist by default?
        # Unreal does Public/Private folders.
        # Let's trust the rules for now, but auto-add "Public" if it exists is a nice QoL.
        if os.path.exists(os.path.join(module_path, "Public")):
             public_incs.append(os.path.join(module_path, "Public").replace("\\", "/"))
        
        if rules.type != ModuleType.Interface:
            if public_incs:
                out += f"target_include_directories({module_name} PUBLIC\n    " + "\n    ".join([f'"{p}"' for p in public_incs]) + "\n)\n"
            if private_incs:
                out += f"target_include_directories({module_name} PRIVATE\n    " + "\n    ".join([f'"{p}"' for p in private_incs]) + "\n)\n"

            # System Library Paths
            if rules.public_system_library_paths:
                # Sanitized paths
                lib_paths = [p.replace("\\", "/") for p in rules.public_system_library_paths]
                # Note: target_link_directories is available in CMake 3.13+
                out += f"target_link_directories({module_name} PUBLIC\n    " + "\n    ".join([f'"{p}"' for p in lib_paths]) + "\n)\n"

            # Dependencies (Internal + System)
            all_public_deps = rules.public_dependencies + rules.public_system_libraries
            
            if all_public_deps:
                out += f"target_link_libraries({module_name} PUBLIC " + " ".join(all_public_deps) + ")\n"
            if rules.private_dependencies:
                out += f"target_link_libraries({module_name} PRIVATE " + " ".join(rules.private_dependencies) + ")\n"
                
            out += f"setup_smith_module({module_name})\n"
        
        else:
             # Interface libraries
             if public_incs:
                out += f"target_include_directories({module_name} INTERFACE\n    " + "\n    ".join([f'"{p}"' for p in public_incs]) + "\n)\n"
             if rules.public_dependencies:
                out += f"target_link_libraries({module_name} INTERFACE " + " ".join(rules.public_dependencies) + ")\n"

        return out

    def _find_sources(self, path: str) -> List[str]:
        extensions = {".cpp", ".c", ".cc", ".h", ".hpp"}
        sources = []
        for root, dirs, files in os.walk(path):
            for file in files:
                if os.path.splitext(file)[1] in extensions:
                    sources.append(os.path.join(root, file))
        return sources
