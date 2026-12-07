from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResultCode(str, Enum):
    """The result of the analysis. If the status is NOT_CONNECTED, check the reason code."""

    CONNECTED = "CONNECTED"
    NOT_CONNECTED = "NOT_CONNECTED"

    __str__ = str.__str__


ResultCodeOrStr: TypeAlias = Annotated[ResultCode | str, open_enum_validator(ResultCode)]
