from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAwsNetworkManagerGlobalNetworksApi(str, Enum):
    """The state of the global network."""

    PENDING = "PENDING"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


StateAwsNetworkManagerGlobalNetworksApiOrStr: TypeAlias = Annotated[
    StateAwsNetworkManagerGlobalNetworksApi | str, open_enum_validator(StateAwsNetworkManagerGlobalNetworksApi)
]
