from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAwsNetworkManagerDevicesApi(str, Enum):
    """The device state."""

    PENDING = "PENDING"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


StateAwsNetworkManagerDevicesApiOrStr: TypeAlias = Annotated[
    StateAwsNetworkManagerDevicesApi | str, open_enum_validator(StateAwsNetworkManagerDevicesApi)
]
