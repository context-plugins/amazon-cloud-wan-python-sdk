from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAwsNetworkManagerConnectPeersApi(str, Enum):
    """The state of the Connect peer."""

    CREATING = "CREATING"
    FAILED = "FAILED"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"

    __str__ = str.__str__


StateAwsNetworkManagerConnectPeersApiOrStr: TypeAlias = Annotated[
    StateAwsNetworkManagerConnectPeersApi | str, open_enum_validator(StateAwsNetworkManagerConnectPeersApi)
]
