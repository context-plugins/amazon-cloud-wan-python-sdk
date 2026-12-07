from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateListPeerings(str, Enum):
    CREATING = "CREATING"
    FAILED = "FAILED"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"

    __str__ = str.__str__


StateListPeeringsOrStr: TypeAlias = Annotated[StateListPeerings | str, open_enum_validator(StateListPeerings)]
