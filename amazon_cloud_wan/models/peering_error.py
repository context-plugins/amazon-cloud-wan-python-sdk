from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_peering_error import CodePeeringErrorOrStr
from .permissions_error_context import PermissionsErrorContext, PermissionsErrorContextDict


class PeeringError(SdkBaseModel):
    code: Optional[CodePeeringErrorOrStr] = Field(default=UNSET, alias="Code")
    """The error code for the peering request."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message associated with the error code."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The ARN of the requested peering resource."""

    request_id: Optional[str] = Field(default=UNSET, alias="RequestId")
    """The ID of the Peering request."""

    missing_permissions_context: Optional[PermissionsErrorContext] = Field(
        default=UNSET, alias="MissingPermissionsContext"
    )


class PeeringErrorDict(TypedDict):
    code: NotRequired[CodePeeringErrorOrStr]
    message: NotRequired[str]
    resource_arn: NotRequired[str]
    request_id: NotRequired[str]
    missing_permissions_context: NotRequired[PermissionsErrorContextDict]
