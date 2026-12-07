from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connect_attachment_options import ConnectAttachmentOptions, ConnectAttachmentOptionsDict
from .enums.nat_gateway_support_connect_attachments_request import NatGatewaySupportConnectAttachmentsRequestOrStr
from .nat_rule_request import NatRuleRequest, NatRuleRequestDict
from .tag_model import TagModel, TagModelDict


class ConnectAttachmentsRequest(SdkBaseModel):
    core_network_id: str = Field(alias="CoreNetworkId")
    """The ID of a core network where you want to create the attachment."""

    edge_location: str = Field(alias="EdgeLocation")
    """The Region where the edge is located."""

    transport_attachment_id: str = Field(alias="TransportAttachmentId")
    """The ID of the attachment between the two connections."""

    routing_policy_label: Optional[str] = Field(default=UNSET, alias="RoutingPolicyLabel")
    """The routing policy label to apply to the Connect attachment for traffic routing decisions."""

    nat_gateway_support: Optional[NatGatewaySupportConnectAttachmentsRequestOrStr] = Field(
        default=UNSET, alias="NatGatewaySupport"
    )
    """Specifies whether to enable NAT gateway support on the Connect attachment. NAT is supported only on Connect
    attachments that use the GRE tunnel protocol. Tunnel-less Connect attachments aren't supported. To enable NAT
    gateway support, you must also specify at least one NAT rule. If you don't specify a value, NAT gateway support is
    disabled. Only the core network owner can configure NAT on an attachment."""

    nat_gateway_rules: Optional[list[NatRuleRequest]] = Field(default=UNSET, alias="NatGatewayRules")
    """The NAT rules for the Connect attachment, up to 50 rules."""

    options: ConnectAttachmentOptions = Field(alias="Options")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The list of key-value tags associated with the request."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The client token associated with the request."""


class ConnectAttachmentsRequestDict(TypedDict):
    core_network_id: str
    edge_location: str
    transport_attachment_id: str
    routing_policy_label: NotRequired[str]
    nat_gateway_support: NotRequired[NatGatewaySupportConnectAttachmentsRequestOrStr]
    nat_gateway_rules: NotRequired[list[NatRuleRequestDict]]
    options: ConnectAttachmentOptionsDict
    tags: NotRequired[list[TagModelDict]]
    client_token: NotRequired[str]
