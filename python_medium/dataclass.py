from dataclasses import dataclass, field

@dataclass
class Task:
	name : str
	tags: list = field(default_factory=list)

print(Task('pay'))
