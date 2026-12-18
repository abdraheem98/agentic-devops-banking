from .ollama_client import ask
class Agent:
    def __init__(self,name,role): self.name,self.role=name,role
    def review(self,evidence):
        return ask(f"You are {self.name}. {self.role} Analyze only supplied evidence. Never claim a command ran unless evidence shows it. Do not output shell commands. Return findings, risks, recommendation.",evidence)
class CodeAgent(Agent):
    def __init__(self): super().__init__("Code Analysis Agent","Review application files and packaging readiness.")
class TestAgent(Agent):
    def __init__(self): super().__init__("Testing Agent","Review test and compile-check results.")
class SecurityAgent(Agent):
    def __init__(self): super().__init__("Security Agent","Review dependency and filesystem scan findings.")
class BuildAgent(Agent):
    def __init__(self): super().__init__("Build Agent","Review Docker image build evidence.")
class DeployAgent(Agent):
    def __init__(self): super().__init__("Deployment Agent","Review deployment results; you cannot approve deployment.")
class MonitorAgent(Agent):
    def __init__(self): super().__init__("Monitoring Agent","Review service health and monitoring evidence.")
