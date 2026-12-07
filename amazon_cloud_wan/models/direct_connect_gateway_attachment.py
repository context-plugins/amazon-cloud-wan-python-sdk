from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment import Attachment, AttachmentDict


class DirectConnectGatewayAttachment(SdkBaseModel):
    attachment: Optional[Attachment] = Field(default=UNSET, alias="Attachment")
    direct_connect_gateway_arn: Optional[str] = Field(default=UNSET, alias="DirectConnectGatewayArn")
    """The Direct Connect gateway attachment ARN."""


class DirectConnectGatewayAttachmentDict(TypedDict):
    attachment: NotRequired[AttachmentDict]
    direct_connect_gateway_arn: NotRequired[str]
