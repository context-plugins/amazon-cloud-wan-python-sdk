from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCoreNetworkChangeEvent(str, Enum):
    """The status of the core network change event."""

    NOT_STARTED = "NOT_STARTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusCoreNetworkChangeEventOrStr: TypeAlias = Annotated[
    StatusCoreNetworkChangeEvent | str, open_enum_validator(StatusCoreNetworkChangeEvent)
]
