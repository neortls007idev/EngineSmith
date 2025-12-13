from SmithBuildTool import ModuleRules, ModuleType

class UnitTests(ModuleRules):
    def __init__(self, target):
        super().__init__(target)
        self.type = ModuleType.Executable
        self.public_dependencies = ["Core"]
