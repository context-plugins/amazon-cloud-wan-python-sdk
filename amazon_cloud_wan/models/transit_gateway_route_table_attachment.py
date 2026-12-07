from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment import Attachment, AttachmentDict


class TransitGatewayRouteTableAttachment(SdkBaseModel):
    attachment: Optional[Attachment] = Field(default=UNSET, alias="Attachment")
    peering_id: Optional[str] = Field(default=UNSET, alias="PeeringId")
    """The ID of the peering attachment."""

    transit_gateway_route_table_arn: Optional[str] = Field(default=UNSET, alias="TransitGatewayRouteTableArn")
    """The ARN of the transit gateway attachment route table. For example, "TransitGatewayRouteTableArn":
    "arn:aws:ec2:us-west-2:123456789012:transit-gateway-route-table/tgw-rtb-9876543210123456"."""


class TransitGatewayRouteTableAttachmentDict(TypedDict):
    attachment: NotRequired[AttachmentDict]
    peering_id: NotRequired[str]
    transit_gateway_route_table_arn: NotRequired[str]
