from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRouteAnalysis(str, Enum):
    """The status of the route analysis."""

    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusRouteAnalysisOrStr: TypeAlias = Annotated[StatusRouteAnalysis | str, open_enum_validator(StatusRouteAnalysis)]
