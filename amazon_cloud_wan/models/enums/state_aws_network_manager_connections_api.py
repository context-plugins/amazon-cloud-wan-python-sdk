from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAwsNetworkManagerConnectionsApi(str, Enum):
    """The state of the connection."""

    PENDING = "PENDING"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


StateAwsNetworkManagerConnectionsApiOrStr: TypeAlias = Annotated[
    StateAwsNetworkManagerConnectionsApi | str, open_enum_validator(StateAwsNetworkManagerConnectionsApi)
]
