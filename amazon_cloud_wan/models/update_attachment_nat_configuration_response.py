from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.nat_gateway_support_update_attachment_nat_configuration_response import (
    NatGatewaySupportUpdateAttachmentNatConfigurationResponseOrStr,
)
from .nat_rule import NatRule, NatRuleDict


class UpdateAttachmentNatConfigurationResponse(SdkBaseModel):
    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The ID of the attachment."""

    nat_gateway_support: Optional[NatGatewaySupportUpdateAttachmentNatConfigurationResponseOrStr] = Field(
        default=UNSET, alias="NatGatewaySupport"
    )
    """The state of NAT gateway support on the attachment. The transitional states ENABLING and DISABLING change to
    ENABLED or DISABLED after the update is applied. The state is PENDING_ATTACHMENT_ACCEPTANCE when NAT gateway support
    is enabled on an attachment that is pending acceptance."""

    nat_system_route_support: Optional[bool] = Field(default=UNSET, alias="NatSystemRouteSupport")
    """Indicates whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT
    rules."""

    nat_gateway_rules: Optional[list[NatRule]] = Field(default=UNSET, alias="NatGatewayRules")
    """The NAT rules of the attachment, including rules that are being deleted."""


class UpdateAttachmentNatConfigurationResponseDict(TypedDict):
    attachment_id: NotRequired[str]
    nat_gateway_support: NotRequired[NatGatewaySupportUpdateAttachmentNatConfigurationResponseOrStr]
    nat_system_route_support: NotRequired[bool]
    nat_gateway_rules: NotRequired[list[NatRuleDict]]
