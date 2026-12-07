from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RouteTableType(str, Enum):
    """The route table type."""

    TRANSIT_GATEWAY_ROUTE_TABLE = "TRANSIT_GATEWAY_ROUTE_TABLE"
    CORE_NETWORK_SEGMENT = "CORE_NETWORK_SEGMENT"
    NETWORK_FUNCTION_GROUP = "NETWORK_FUNCTION_GROUP"

    __str__ = str.__str__


RouteTableTypeOrStr: TypeAlias = Annotated[RouteTableType | str, open_enum_validator(RouteTableType)]
