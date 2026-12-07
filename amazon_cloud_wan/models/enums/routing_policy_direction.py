from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoutingPolicyDirection(str, Enum):
    """The routing policy direction (inbound/outbound) in the core network change values."""

    INBOUND = "inbound"
    OUTBOUND = "outbound"

    __str__ = str.__str__


RoutingPolicyDirectionOrStr: TypeAlias = Annotated[
    RoutingPolicyDirection | str, open_enum_validator(RoutingPolicyDirection)
]
