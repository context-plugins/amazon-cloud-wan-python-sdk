from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateGlobalNetworksNetworkRoutesRequest(str, Enum):
    ACTIVE = "ACTIVE"
    BLACKHOLE = "BLACKHOLE"

    __str__ = str.__str__


StateGlobalNetworksNetworkRoutesRequestOrStr: TypeAlias = Annotated[
    StateGlobalNetworksNetworkRoutesRequest | str, open_enum_validator(StateGlobalNetworksNetworkRoutesRequest)
]
