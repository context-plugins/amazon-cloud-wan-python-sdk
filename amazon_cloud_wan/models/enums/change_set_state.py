from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChangeSetState(str, Enum):
    """The state of a core network policy."""

    PENDING_GENERATION = "PENDING_GENERATION"
    FAILED_GENERATION = "FAILED_GENERATION"
    READY_TO_EXECUTE = "READY_TO_EXECUTE"
    EXECUTING = "EXECUTING"
    EXECUTION_SUCCEEDED = "EXECUTION_SUCCEEDED"
    OUT_OF_DATE = "OUT_OF_DATE"

    __str__ = str.__str__


ChangeSetStateOrStr: TypeAlias = Annotated[ChangeSetState | str, open_enum_validator(ChangeSetState)]
