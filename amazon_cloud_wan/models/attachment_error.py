from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_aws_network_manager_direct_connect_gateway_attachments_api import (
    CodeAwsNetworkManagerDirectConnectGatewayAttachmentsApiOrStr,
)


class AttachmentError(SdkBaseModel):
    code: Optional[CodeAwsNetworkManagerDirectConnectGatewayAttachmentsApiOrStr] = Field(default=UNSET, alias="Code")
    """The error code for the attachment request."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message associated with the error code."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The ARN of the requested attachment resource."""

    request_id: Optional[str] = Field(default=UNSET, alias="RequestId")
    """The ID of the attachment request."""


class AttachmentErrorDict(TypedDict):
    code: NotRequired[CodeAwsNetworkManagerDirectConnectGatewayAttachmentsApiOrStr]
    message: NotRequired[str]
    resource_arn: NotRequired[str]
    request_id: NotRequired[str]
