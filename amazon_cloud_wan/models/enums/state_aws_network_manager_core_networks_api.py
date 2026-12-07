from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAwsNetworkManagerCoreNetworksApi(str, Enum):
    """The current state of a core network."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"

    __str__ = str.__str__


StateAwsNetworkManagerCoreNetworksApiOrStr: TypeAlias = Annotated[
    StateAwsNetworkManagerCoreNetworksApi | str, open_enum_validator(StateAwsNetworkManagerCoreNetworksApi)
]
