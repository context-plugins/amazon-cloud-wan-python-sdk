from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .direct_connect_gateway_attachment import DirectConnectGatewayAttachment, DirectConnectGatewayAttachmentDict


class CreateDirectConnectGatewayAttachmentResponse(SdkBaseModel):
    direct_connect_gateway_attachment: Optional[DirectConnectGatewayAttachment] = Field(
        default=UNSET, alias="DirectConnectGatewayAttachment"
    )


class CreateDirectConnectGatewayAttachmentResponseDict(TypedDict):
    direct_connect_gateway_attachment: NotRequired[DirectConnectGatewayAttachmentDict]
