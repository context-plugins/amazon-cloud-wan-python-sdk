from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_attachment import VpcAttachment, VpcAttachmentDict


class CreateVpcAttachmentResponse(SdkBaseModel):
    vpc_attachment: Optional[VpcAttachment] = Field(default=UNSET, alias="VpcAttachment")


class CreateVpcAttachmentResponseDict(TypedDict):
    vpc_attachment: NotRequired[VpcAttachmentDict]
