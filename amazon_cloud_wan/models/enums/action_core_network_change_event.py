from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionCoreNetworkChangeEvent(str, Enum):
    """The action taken for the change event."""

    ADD = "ADD"
    MODIFY = "MODIFY"
    REMOVE = "REMOVE"

    __str__ = str.__str__


ActionCoreNetworkChangeEventOrStr: TypeAlias = Annotated[
    ActionCoreNetworkChangeEvent | str, open_enum_validator(ActionCoreNetworkChangeEvent)
]
