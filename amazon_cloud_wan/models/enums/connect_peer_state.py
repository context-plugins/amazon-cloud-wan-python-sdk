from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectPeerState(str, Enum):
    """The state of a Connect peer."""

    CREATING = "CREATING"
    FAILED = "FAILED"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"

    __str__ = str.__str__


ConnectPeerStateOrStr: TypeAlias = Annotated[ConnectPeerState | str, open_enum_validator(ConnectPeerState)]
