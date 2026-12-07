from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AliasCoreNetworkPolicyVersion(str, Enum):
    """Whether a core network policy is the current policy or the most recently submitted policy."""

    LIVE = "LIVE"
    LATEST = "LATEST"

    __str__ = str.__str__


AliasCoreNetworkPolicyVersionOrStr: TypeAlias = Annotated[
    AliasCoreNetworkPolicyVersion | str, open_enum_validator(AliasCoreNetworkPolicyVersion)
]
