from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.nat_gateway_support_direct_connect_gateway_attachments_request import (
    NatGatewaySupportDirectConnectGatewayAttachmentsRequestOrStr,
)
from .nat_rule_request import NatRuleRequest, NatRuleRequestDict
from .tag_model import TagModel, TagModelDict


class DirectConnectGatewayAttachmentsRequest(SdkBaseModel):
    core_network_id: str = Field(alias="CoreNetworkId")
    """The ID of the Cloud WAN core network that the Direct Connect gateway attachment should be attached to."""

    direct_connect_gateway_arn: str = Field(alias="DirectConnectGatewayArn")
    """The ARN of the Direct Connect gateway attachment."""

    routing_policy_label: Optional[str] = Field(default=UNSET, alias="RoutingPolicyLabel")
    """The routing policy label to apply to the Direct Connect Gateway attachment for traffic routing decisions."""

    edge_locations: list[str] = Field(alias="EdgeLocations")
    """One or more core network edge locations that the Direct Connect gateway attachment is associated with."""

    nat_gateway_support: Optional[NatGatewaySupportDirectConnectGatewayAttachmentsRequestOrStr] = Field(
        default=UNSET, alias="NatGatewaySupport"
    )
    """Specifies whether to enable NAT gateway support on the Direct Connect gateway attachment. To enable NAT gateway
    support, you must also specify at least one NAT rule. If you don't specify a value, NAT gateway support is disabled.
    Only the core network owner can configure NAT on an attachment."""

    nat_system_route_support: Optional[bool] = Field(default=UNSET, alias="NatSystemRouteSupport")
    """Specifies whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules.
    System routes have a route type of SYSTEM. NAT is applied to traffic whether or not this option is enabled. The
    default is true."""

    nat_gateway_rules: Optional[list[NatRuleRequest]] = Field(default=UNSET, alias="NatGatewayRules")
    """The NAT rules for the Direct Connect gateway attachment, up to 50 rules."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key value tags to apply to the Direct Connect gateway attachment during creation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """client token"""


class DirectConnectGatewayAttachmentsRequestDict(TypedDict):
    core_network_id: str
    direct_connect_gateway_arn: str
    routing_policy_label: NotRequired[str]
    edge_locations: list[str]
    nat_gateway_support: NotRequired[NatGatewaySupportDirectConnectGatewayAttachmentsRequestOrStr]
    nat_system_route_support: NotRequired[bool]
    nat_gateway_rules: NotRequired[list[NatRuleRequestDict]]
    tags: NotRequired[list[TagModelDict]]
    client_token: NotRequired[str]
