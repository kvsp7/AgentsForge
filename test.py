from dataclasses import dataclass

@dataclass
class M:
    s : str
a = M(s="Hi")

print(a.to_dict())