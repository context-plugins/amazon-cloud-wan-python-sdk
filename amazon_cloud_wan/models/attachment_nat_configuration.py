from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.nat_gateway_support_attachment_nat_configuration import NatGatewaySupportAttachmentNatConfigurationOrStr
from .nat_rule import NatRule, NatRuleDict


class AttachmentNatConfiguration(SdkBaseModel):
    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The ID of the attachment."""

    nat_gateway_support: Optional[NatGatewaySupportAttachmentNatConfigurationOrStr] = Field(
        default=UNSET, alias="NatGatewaySupport"
    )
    """The state of NAT gateway support on the attachment."""

    nat_system_route_support: Optional[bool] = Field(default=UNSET, alias="NatSystemRouteSupport")
    """Indicates whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT
    rules."""

    nat_gateway_rules: Optional[list[NatRule]] = Field(default=UNSET, alias="NatGatewayRules")
    """The NAT rules of the attachment."""


class AttachmentNatConfigurationDict(TypedDict):
    attachment_id: NotRequired[str]
    nat_gateway_support: NotRequired[NatGatewaySupportAttachmentNatConfigurationOrStr]
    nat_system_route_support: NotRequired[bool]
    nat_gateway_rules: NotRequired[list[NatRuleDict]]
