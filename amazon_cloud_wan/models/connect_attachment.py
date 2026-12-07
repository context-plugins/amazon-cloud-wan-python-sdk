from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment import Attachment, AttachmentDict
from .connect_attachment_options import ConnectAttachmentOptions, ConnectAttachmentOptionsDict


class ConnectAttachment(SdkBaseModel):
    attachment: Optional[Attachment] = Field(default=UNSET, alias="Attachment")
    transport_attachment_id: Optional[str] = Field(default=UNSET, alias="TransportAttachmentId")
    """The ID of the transport attachment."""

    options: Optional[ConnectAttachmentOptions] = Field(default=UNSET, alias="Options")


class ConnectAttachmentDict(TypedDict):
    attachment: NotRequired[AttachmentDict]
    transport_attachment_id: NotRequired[str]
    options: NotRequired[ConnectAttachmentOptionsDict]
