from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TransitGatewayRouteTableAttachmentsRequest(SdkBaseModel):
    peering_id: str = Field(alias="PeeringId")
    """The ID of the peer for the"""

    transit_gateway_route_table_arn: str = Field(alias="TransitGatewayRouteTableArn")
    """The ARN of the transit gateway route table for the attachment request. For example,
    "TransitGatewayRouteTableArn":
    "arn:aws:ec2:us-west-2:123456789012:transit-gateway-route-table/tgw-rtb-9876543210123456"."""

    routing_policy_label: Optional[str] = Field(default=UNSET, alias="RoutingPolicyLabel")
    """The routing policy label to apply to the Transit Gateway route table attachment for traffic routing decisions."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The list of key-value tags associated with the request."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The client token associated with the request."""


class TransitGatewayRouteTableAttachmentsRequestDict(TypedDict):
    peering_id: str
    transit_gateway_route_table_arn: str
    routing_policy_label: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    client_token: NotRequired[str]
