from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Action(str, Enum):
    """The action to take for a core network."""

    ADD = "ADD"
    MODIFY = "MODIFY"
    REMOVE = "REMOVE"

    __str__ = str.__str__


ActionOrStr: TypeAlias = Annotated[Action | str, open_enum_validator(Action)]
