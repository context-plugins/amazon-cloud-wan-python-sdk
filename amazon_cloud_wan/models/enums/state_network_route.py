from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateNetworkRoute(str, Enum):
    """The route state. The possible values are active and blackhole."""

    ACTIVE = "ACTIVE"
    BLACKHOLE = "BLACKHOLE"

    __str__ = str.__str__


StateNetworkRouteOrStr: TypeAlias = Annotated[StateNetworkRoute | str, open_enum_validator(StateNetworkRoute)]
