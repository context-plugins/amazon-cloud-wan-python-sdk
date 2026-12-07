from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoreNetworkPolicyError(SdkBaseModel):
    error_code: str = Field(alias="ErrorCode")
    """The error code associated with a core network policy error."""

    message: str = Field(alias="Message")
    """The message associated with a core network policy error code."""

    path: Optional[str] = Field(default=UNSET, alias="Path")
    """The JSON path where the error was discovered in the policy document."""


class CoreNetworkPolicyErrorDict(TypedDict):
    error_code: str
    message: str
    path: NotRequired[str]
