import uuid
from dataclasses import dataclass, asdict

@dataclass
class Contact:
    name: str
    phone: str
    email: str
    city: str
    company: str
    is_favorite: bool = False
    id: str = None

    def __post_init__(self):
        if self.id is None:
            self.id = str(uuid.uuid4())

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        return cls(**data)
