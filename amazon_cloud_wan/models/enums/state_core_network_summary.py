from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateCoreNetworkSummary(str, Enum):
    """The state of a core network."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"

    __str__ = str.__str__


StateCoreNetworkSummaryOrStr: TypeAlias = Annotated[
    StateCoreNetworkSummary | str, open_enum_validator(StateCoreNetworkSummary)
]
