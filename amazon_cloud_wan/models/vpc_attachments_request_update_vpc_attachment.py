from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_options import VpcOptions, VpcOptionsDict


class VpcAttachmentsRequestUpdateVpcAttachment(SdkBaseModel):
    add_subnet_arns: Optional[list[str]] = Field(default=UNSET, alias="AddSubnetArns")
    """Adds a subnet ARN to the VPC attachment."""

    remove_subnet_arns: Optional[list[str]] = Field(default=UNSET, alias="RemoveSubnetArns")
    """Removes a subnet ARN from the attachment."""

    options: Optional[VpcOptions] = Field(default=UNSET, alias="Options")


class VpcAttachmentsRequestUpdateVpcAttachmentDict(TypedDict):
    add_subnet_arns: NotRequired[list[str]]
    remove_subnet_arns: NotRequired[list[str]]
    options: NotRequired[VpcOptionsDict]
