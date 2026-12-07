from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.nat_gateway_support_site_to_site_vpn_attachments_request import (
    NatGatewaySupportSiteToSiteVpnAttachmentsRequestOrStr,
)
from .nat_rule_request import NatRuleRequest, NatRuleRequestDict
from .tag_model import TagModel, TagModelDict


class SiteToSiteVpnAttachmentsRequest(SdkBaseModel):
    core_network_id: str = Field(alias="CoreNetworkId")
    """The ID of a core network where you're creating a site-to-site VPN attachment."""

    vpn_connection_arn: str = Field(alias="VpnConnectionArn")
    """The ARN identifying the VPN attachment."""

    routing_policy_label: Optional[str] = Field(default=UNSET, alias="RoutingPolicyLabel")
    """The routing policy label to apply to the Site-to-Site VPN attachment for traffic routing decisions."""

    nat_gateway_support: Optional[NatGatewaySupportSiteToSiteVpnAttachmentsRequestOrStr] = Field(
        default=UNSET, alias="NatGatewaySupport"
    )
    """Specifies whether to enable NAT gateway support on the Site-to-Site VPN attachment. To enable NAT gateway
    support, you must also specify at least one NAT rule. If you don't specify a value, NAT gateway support is disabled.
    Only the core network owner can configure NAT on an attachment."""

    nat_system_route_support: Optional[bool] = Field(default=UNSET, alias="NatSystemRouteSupport")
    """Specifies whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules.
    System routes have a route type of SYSTEM. NAT is applied to traffic whether or not this option is enabled. The
    default is true for VPN connections that use BGP and false for VPN connections that use static routing. If the VPN
    connection uses static routing, you must specify false or omit this parameter."""

    nat_gateway_rules: Optional[list[NatRuleRequest]] = Field(default=UNSET, alias="NatGatewayRules")
    """The NAT rules for the Site-to-Site VPN attachment, up to 50 rules."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the request."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The client token associated with the request."""


class SiteToSiteVpnAttachmentsRequestDict(TypedDict):
    core_network_id: str
    vpn_connection_arn: str
    routing_policy_label: NotRequired[str]
    nat_gateway_support: NotRequired[NatGatewaySupportSiteToSiteVpnAttachmentsRequestOrStr]
    nat_system_route_support: NotRequired[bool]
    nat_gateway_rules: NotRequired[list[NatRuleRequestDict]]
    tags: NotRequired[list[TagModelDict]]
    client_token: NotRequired[str]
