from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code import CodeOrStr


class ConnectPeerError(SdkBaseModel):
    code: Optional[CodeOrStr] = Field(default=UNSET, alias="Code")
    """The error code for the Connect peer request."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message associated with the error code."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The ARN of the requested Connect peer resource."""

    request_id: Optional[str] = Field(default=UNSET, alias="RequestId")
    """The ID of the Connect peer request."""


class ConnectPeerErrorDict(TypedDict):
    code: NotRequired[CodeOrStr]
    message: NotRequired[str]
    resource_arn: NotRequired[str]
    request_id: NotRequired[str]
