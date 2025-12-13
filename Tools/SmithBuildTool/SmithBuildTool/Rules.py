import os
from enum import Enum
from typing import List

class ModuleType(Enum):
    Library = 0
    Executable = 1
    Interface = 2

class ModuleRules:
    """Base class for all EngineSmith modules."""
    def __init__(self, target):
        self.name: str = ""
        self.path: str = ""  # Set by the build system
        self.type: ModuleType = ModuleType.Library
        
        # Dependencies (other module names)
        self.public_dependencies: List[str] = []
        self.private_dependencies: List[str] = []
        
        # Include paths (relative to module directory)
        self.public_include_paths: List[str] = []
        self.private_include_paths: List[str] = []
        
        # Preprocessor definitions
        self.public_definitions: List[str] = []
        self.private_definitions: List[str] = []

        # External System Libraries
        self.public_system_libraries: List[str] = []   # e.g., "user32.lib", "vulkan"
        self.public_system_library_paths: List[str] = [] # e.g., "C:/VulkanSDK/Lib"

class TargetType(Enum):
    Game = 0
    Editor = 1
    Server = 2
    Program = 3

class TargetRules:
    """Base class for build targets (e.g. MyGameEditor, MyGame)."""
    def __init__(self):
        self.name: str = ""
        self.type: TargetType = TargetType.Game
        self.output_name: str = ""
        
        # The primary module to launch
        self.launch_module: str = ""
        
        # Extra modules to include in the build
        self.extra_modules: List[str] = []
