from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGlobalNetworksNetworkRoutesRequest(str, Enum):
    PROPAGATED = "PROPAGATED"
    STATIC = "STATIC"
    SYSTEM = "SYSTEM"

    __str__ = str.__str__


TypeGlobalNetworksNetworkRoutesRequestOrStr: TypeAlias = Annotated[
    TypeGlobalNetworksNetworkRoutesRequest | str, open_enum_validator(TypeGlobalNetworksNetworkRoutesRequest)
]
