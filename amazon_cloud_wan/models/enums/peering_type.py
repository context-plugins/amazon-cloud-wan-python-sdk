from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PeeringType(str, Enum):
    """The type of peering. This will be TRANSIT_GATEWAY."""

    TRANSIT_GATEWAY = "TRANSIT_GATEWAY"

    __str__ = str.__str__


PeeringTypeOrStr: TypeAlias = Annotated[PeeringType | str, open_enum_validator(PeeringType)]
