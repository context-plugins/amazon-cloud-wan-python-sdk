from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.nat_gateway_support_attachments_nat_configuration_request import (
    NatGatewaySupportAttachmentsNatConfigurationRequestOrStr,
)
from .nat_rule_request import NatRuleRequest, NatRuleRequestDict


class AttachmentsNatConfigurationRequest(SdkBaseModel):
    nat_gateway_support: Optional[NatGatewaySupportAttachmentsNatConfigurationRequestOrStr] = Field(
        default=UNSET, alias="NatGatewaySupport"
    )
    """Specifies whether to enable or disable NAT gateway support on the attachment. When you disable NAT gateway
    support, the attachment keeps its NAT rules but doesn't apply them. To enable NAT gateway support, the attachment
    must have at least one NAT rule, either specified in this request or already configured on the attachment. If you
    omit this parameter, NAT gateway support is unchanged."""

    nat_system_route_support: Optional[bool] = Field(default=UNSET, alias="NatSystemRouteSupport")
    """Specifies whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules.
    System routes have a route type of SYSTEM. NAT is applied to traffic whether or not this option is enabled. If you
    omit this parameter, the current value is unchanged."""

    nat_gateway_rules: Optional[list[NatRuleRequest]] = Field(default=UNSET, alias="NatGatewayRules")
    """The complete set of NAT rules for the attachment, up to 50 rules. The rules that you specify replace the existing
    rules of the attachment, matched by rule number. Existing rules that aren't included in the request are deleted. To
    delete all NAT rules, specify an empty list. You can delete all NAT rules only when NAT gateway support is disabled,
    or when you disable it in the same request. If you omit this parameter, the existing rules are unchanged."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The client token associated with the request."""


class AttachmentsNatConfigurationRequestDict(TypedDict):
    nat_gateway_support: NotRequired[NatGatewaySupportAttachmentsNatConfigurationRequestOrStr]
    nat_system_route_support: NotRequired[bool]
    nat_gateway_rules: NotRequired[list[NatRuleRequestDict]]
    client_token: NotRequired[str]
