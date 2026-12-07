from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAwsNetworkManagerLinksApi(str, Enum):
    """The state of the link."""

    PENDING = "PENDING"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


StateAwsNetworkManagerLinksApiOrStr: TypeAlias = Annotated[
    StateAwsNetworkManagerLinksApi | str, open_enum_validator(StateAwsNetworkManagerLinksApi)
]
