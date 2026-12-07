from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attachment_error import AttachmentError, AttachmentErrorDict
from .enums.attachment_type import AttachmentTypeOrStr
from .enums.nat_gateway_support import NatGatewaySupportOrStr
from .enums.state_aws_network_manager_direct_connect_gateway_attachments_api import (
    StateAwsNetworkManagerDirectConnectGatewayAttachmentsApiOrStr,
)
from .proposed_network_function_group_change import (
    ProposedNetworkFunctionGroupChange,
    ProposedNetworkFunctionGroupChangeDict,
)
from .proposed_segment_change import ProposedSegmentChange, ProposedSegmentChangeDict
from .tag_model import TagModel, TagModelDict


class Attachment(SdkBaseModel):
    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of a core network."""

    core_network_arn: Optional[str] = Field(default=UNSET, alias="CoreNetworkArn")
    """The ARN of a core network."""

    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The ID of the attachment."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="OwnerAccountId")
    """The ID of the attachment account owner."""

    attachment_type: Optional[AttachmentTypeOrStr] = Field(default=UNSET, alias="AttachmentType")
    """The type of attachment."""

    state: Optional[StateAwsNetworkManagerDirectConnectGatewayAttachmentsApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the attachment."""

    edge_location: Optional[str] = Field(default=UNSET, alias="EdgeLocation")
    """The Region where the edge is located. This is returned for all attachment types except a Direct Connect gateway
    attachment, which instead returns EdgeLocations."""

    edge_locations: Optional[list[str]] = Field(default=UNSET, alias="EdgeLocations")
    """The edge locations that the Direct Connect gateway is associated with. This is returned only for Direct Connect
    gateway attachments. All other attachment types retrun EdgeLocation."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The attachment resource ARN."""

    attachment_policy_rule_number: Optional[int] = Field(default=UNSET, alias="AttachmentPolicyRuleNumber")
    """The policy rule number associated with the attachment."""

    segment_name: Optional[str] = Field(default=UNSET, alias="SegmentName")
    """The name of the segment attachment."""

    network_function_group_name: Optional[str] = Field(default=UNSET, alias="NetworkFunctionGroupName")
    """The name of the network function group."""

    nat_gateway_support: Optional[NatGatewaySupportOrStr] = Field(default=UNSET, alias="NatGatewaySupport")
    """The state of NAT gateway support on the attachment. This is returned only to the core network owner for
    attachment types that support NAT."""

    nat_system_route_support: Optional[bool] = Field(default=UNSET, alias="NatSystemRouteSupport")
    """Indicates whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules.
    This is returned only to the core network owner for attachment types that support NAT."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the attachment."""

    proposed_segment_change: Optional[ProposedSegmentChange] = Field(default=UNSET, alias="ProposedSegmentChange")
    proposed_network_function_group_change: Optional[ProposedNetworkFunctionGroupChange] = Field(
        default=UNSET, alias="ProposedNetworkFunctionGroupChange"
    )
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the attachment was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The timestamp when the attachment was last updated."""

    last_modification_errors: Optional[list[AttachmentError]] = Field(default=UNSET, alias="LastModificationErrors")
    """Describes the error associated with the attachment request."""


class AttachmentDict(TypedDict):
    core_network_id: NotRequired[str]
    core_network_arn: NotRequired[str]
    attachment_id: NotRequired[str]
    owner_account_id: NotRequired[str]
    attachment_type: NotRequired[AttachmentTypeOrStr]
    state: NotRequired[StateAwsNetworkManagerDirectConnectGatewayAttachmentsApiOrStr]
    edge_location: NotRequired[str]
    edge_locations: NotRequired[list[str]]
    resource_arn: NotRequired[str]
    attachment_policy_rule_number: NotRequired[int]
    segment_name: NotRequired[str]
    network_function_group_name: NotRequired[str]
    nat_gateway_support: NotRequired[NatGatewaySupportOrStr]
    nat_system_route_support: NotRequired[bool]
    tags: NotRequired[list[TagModelDict]]
    proposed_segment_change: NotRequired[ProposedSegmentChangeDict]
    proposed_network_function_group_change: NotRequired[ProposedNetworkFunctionGroupChangeDict]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    last_modification_errors: NotRequired[list[AttachmentErrorDict]]
