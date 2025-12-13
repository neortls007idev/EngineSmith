from SmithBuildTool import ModuleRules, TargetRules, ModuleType, TargetType

class MyGame(ModuleRules):
    def __init__(self, target):
        super().__init__(target)
        self.type = ModuleType.Executable
        self.public_dependencies = ["Core"]
        
class MyGameTarget(TargetRules):
    def __init__(self):
        super().__init__()
        self.type = TargetType.Game
        self.launch_module = "MyGame"
