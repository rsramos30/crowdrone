from dataclasses import dataclass
from enum import StrEnum


class Role(StrEnum):
    admin = "admin"
    researcher = "researcher"
    annotator = "annotator"


@dataclass(slots=True)
class CurrentUser:
    username: str
    role: Role

