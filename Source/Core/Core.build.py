from SmithBuildTool.Rules import ModuleRules, ModuleType

class Core(ModuleRules):
    def __init__(self, target):
        super().__init__(target)
        self.type = ModuleType.Library
        self.public_include_paths.append("Public")
        self.private_include_paths.append("Private")
