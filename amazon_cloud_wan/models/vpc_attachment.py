from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment import Attachment, AttachmentDict
from .vpc_options import VpcOptions, VpcOptionsDict


class VpcAttachment(SdkBaseModel):
    attachment: Optional[Attachment] = Field(default=UNSET, alias="Attachment")
    subnet_arns: Optional[list[str]] = Field(default=UNSET, alias="SubnetArns")
    """The subnet ARNs."""

    options: Optional[VpcOptions] = Field(default=UNSET, alias="Options")


class VpcAttachmentDict(TypedDict):
    attachment: NotRequired[AttachmentDict]
    subnet_arns: NotRequired[list[str]]
    options: NotRequired[VpcOptionsDict]
