from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connect_attachment import ConnectAttachment, ConnectAttachmentDict


class CreateConnectAttachmentResponse(SdkBaseModel):
    connect_attachment: Optional[ConnectAttachment] = Field(default=UNSET, alias="ConnectAttachment")


class CreateConnectAttachmentResponseDict(TypedDict):
    connect_attachment: NotRequired[ConnectAttachmentDict]
