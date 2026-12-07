from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Alias(str, Enum):
    """Whether a core network policy is the current LIVE policy or the most recently submitted policy."""

    LIVE = "LIVE"
    LATEST = "LATEST"

    __str__ = str.__str__


AliasOrStr: TypeAlias = Annotated[Alias | str, open_enum_validator(Alias)]
