from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatePeering(str, Enum):
    """The current state of the peering connection."""

    CREATING = "CREATING"
    FAILED = "FAILED"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"

    __str__ = str.__str__


StatePeeringOrStr: TypeAlias = Annotated[StatePeering | str, open_enum_validator(StatePeering)]
