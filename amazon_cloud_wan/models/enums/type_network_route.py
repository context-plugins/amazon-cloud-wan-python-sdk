from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeNetworkRoute(str, Enum):
    """The route type. The possible values are PROPAGATED, STATIC, and SYSTEM. A SYSTEM route is installed by the core
    network for the NAT CIDR block of an attachment's NAT rule."""

    PROPAGATED = "PROPAGATED"
    STATIC = "STATIC"
    SYSTEM = "SYSTEM"

    __str__ = str.__str__


TypeNetworkRouteOrStr: TypeAlias = Annotated[TypeNetworkRoute | str, open_enum_validator(TypeNetworkRoute)]
