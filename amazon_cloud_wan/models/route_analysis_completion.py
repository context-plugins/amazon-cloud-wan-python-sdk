from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_code import ReasonCodeOrStr
from .enums.result_code import ResultCodeOrStr


class RouteAnalysisCompletion(SdkBaseModel):
    result_code: Optional[ResultCodeOrStr] = Field(default=UNSET, alias="ResultCode")
    """The result of the analysis. If the status is NOT_CONNECTED, check the reason code."""

    reason_code: Optional[ReasonCodeOrStr] = Field(default=UNSET, alias="ReasonCode")
    """The reason code. Available only if a connection is not found. BLACKHOLE_ROUTE_FOR_DESTINATION_FOUND - Found a
    black hole route with the destination CIDR block. CYCLIC_PATH_DETECTED - Found the same resource multiple times
    while traversing the path. INACTIVE_ROUTE_FOR_DESTINATION_FOUND - Found an inactive route with the destination CIDR
    block. MAX_HOPS_EXCEEDED - Analysis exceeded 64 hops without finding the destination. ROUTE_NOT_FOUND - Cannot find
    a route table with the destination CIDR block. TGW_ATTACH_ARN_NO_MATCH - Found an attachment, but not with the
    correct destination ARN. TGW_ATTACH"""

    reason_context: Optional[dict[str, str]] = Field(default=UNSET, alias="ReasonContext")
    """Additional information about the path. Available only if a connection is not found."""


class RouteAnalysisCompletionDict(TypedDict):
    result_code: NotRequired[ResultCodeOrStr]
    reason_code: NotRequired[ReasonCodeOrStr]
    reason_context: NotRequired[dict[str, str]]
