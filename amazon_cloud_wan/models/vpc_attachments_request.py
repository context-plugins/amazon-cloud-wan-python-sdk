from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.nat_gateway_support_vpc_attachments_request import NatGatewaySupportVpcAttachmentsRequestOrStr
from .nat_rule_request import NatRuleRequest, NatRuleRequestDict
from .tag_model import TagModel, TagModelDict
from .vpc_options import VpcOptions, VpcOptionsDict


class VpcAttachmentsRequest(SdkBaseModel):
    core_network_id: str = Field(alias="CoreNetworkId")
    """The ID of a core network for the VPC attachment."""

    vpc_arn: str = Field(alias="VpcArn")
    """The ARN of the VPC."""

    subnet_arns: list[str] = Field(alias="SubnetArns")
    """The subnet ARN of the VPC attachment."""

    options: Optional[VpcOptions] = Field(default=UNSET, alias="Options")
    routing_policy_label: Optional[str] = Field(default=UNSET, alias="RoutingPolicyLabel")
    """The routing policy label to apply to the VPC attachment for traffic routing decisions."""

    nat_gateway_support: Optional[NatGatewaySupportVpcAttachmentsRequestOrStr] = Field(
        default=UNSET, alias="NatGatewaySupport"
    )
    """Specifies whether to enable NAT gateway support on the VPC attachment. To enable NAT gateway support, you must
    also specify at least one NAT rule. If you don't specify a value, NAT gateway support is disabled. Only the core
    network owner can configure NAT on an attachment."""

    nat_gateway_rules: Optional[list[NatRuleRequest]] = Field(default=UNSET, alias="NatGatewayRules")
    """The NAT rules for the VPC attachment, up to 50 rules."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key-value tags associated with the request."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The client token associated with the request."""


class VpcAttachmentsRequestDict(TypedDict):
    core_network_id: str
    vpc_arn: str
    subnet_arns: list[str]
    options: NotRequired[VpcOptionsDict]
    routing_policy_label: NotRequired[str]
    nat_gateway_support: NotRequired[NatGatewaySupportVpcAttachmentsRequestOrStr]
    nat_gateway_rules: NotRequired[list[NatRuleRequestDict]]
    tags: NotRequired[list[TagModelDict]]
    client_token: NotRequired[str]
