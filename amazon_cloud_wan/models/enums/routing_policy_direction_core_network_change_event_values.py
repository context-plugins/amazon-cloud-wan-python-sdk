from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoutingPolicyDirectionCoreNetworkChangeEventValues(str, Enum):
    """The routing policy direction (inbound/outbound) in a core network change event."""

    INBOUND = "inbound"
    OUTBOUND = "outbound"

    __str__ = str.__str__


RoutingPolicyDirectionCoreNetworkChangeEventValuesOrStr: TypeAlias = Annotated[
    RoutingPolicyDirectionCoreNetworkChangeEventValues | str,
    open_enum_validator(RoutingPolicyDirectionCoreNetworkChangeEventValues),
]
