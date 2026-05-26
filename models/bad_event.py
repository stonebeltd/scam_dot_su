from dataclasses import dataclass

from typing_extensions import Literal

@dataclass
class BadEvent:
    event_type: Literal["antivirus", "boss"]
    text: str
