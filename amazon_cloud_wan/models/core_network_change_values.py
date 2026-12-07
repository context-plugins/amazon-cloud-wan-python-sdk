from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.routing_policy_direction import RoutingPolicyDirectionOrStr
from .routing_policy_association_detail import RoutingPolicyAssociationDetail, RoutingPolicyAssociationDetailDict
from .service_insertion_action import ServiceInsertionAction, ServiceInsertionActionDict


class CoreNetworkChangeValues(SdkBaseModel):
    segment_name: Optional[str] = Field(default=UNSET, alias="SegmentName")
    """The names of the segments in a core network."""

    network_function_group_name: Optional[str] = Field(default=UNSET, alias="NetworkFunctionGroupName")
    """The network function group name if the change event is associated with a network function group."""

    edge_locations: Optional[list[str]] = Field(default=UNSET, alias="EdgeLocations")
    """The Regions where edges are located in a core network."""

    asn: Optional[int] = Field(default=UNSET, alias="Asn")
    """The ASN of a core network."""

    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The IP addresses used for a core network."""

    destination_identifier: Optional[str] = Field(default=UNSET, alias="DestinationIdentifier")
    """The ID of the destination."""

    inside_cidr_blocks: Optional[list[str]] = Field(default=UNSET, alias="InsideCidrBlocks")
    """The inside IP addresses used for core network change values."""

    shared_segments: Optional[list[str]] = Field(default=UNSET, alias="SharedSegments")
    """The shared segments for a core network change value."""

    service_insertion_actions: Optional[list[ServiceInsertionAction]] = Field(
        default=UNSET, alias="ServiceInsertionActions"
    )
    """Describes the service insertion action."""

    vpn_ecmp_support: Optional[bool] = Field(default=UNSET, alias="VpnEcmpSupport")
    """Indicates whether Equal Cost Multipath (ECMP) is enabled for the core network."""

    dns_support: Optional[bool] = Field(default=UNSET, alias="DnsSupport")
    """Indicates whether public DNS support is supported. The default is true."""

    security_group_referencing_support: Optional[bool] = Field(default=UNSET, alias="SecurityGroupReferencingSupport")
    """Indicates whether security group referencing is enabled for the core network."""

    routing_policy_direction: Optional[RoutingPolicyDirectionOrStr] = Field(
        default=UNSET, alias="RoutingPolicyDirection"
    )
    """The routing policy direction (inbound/outbound) in the core network change values."""

    routing_policy: Optional[str] = Field(default=UNSET, alias="RoutingPolicy")
    """The routing policy configuration in the core network change values."""

    peer_edge_locations: Optional[list[str]] = Field(default=UNSET, alias="PeerEdgeLocations")
    """The edge locations of peers in the core network change values."""

    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The attachment identifier in the core network change values."""

    routing_policy_association_details: Optional[list[RoutingPolicyAssociationDetail]] = Field(
        default=UNSET, alias="RoutingPolicyAssociationDetails"
    )
    """The names of the routing policies and other association details in the core network change values."""


class CoreNetworkChangeValuesDict(TypedDict):
    segment_name: NotRequired[str]
    network_function_group_name: NotRequired[str]
    edge_locations: NotRequired[list[str]]
    asn: NotRequired[int]
    cidr: NotRequired[str]
    destination_identifier: NotRequired[str]
    inside_cidr_blocks: NotRequired[list[str]]
    shared_segments: NotRequired[list[str]]
    service_insertion_actions: NotRequired[list[ServiceInsertionActionDict]]
    vpn_ecmp_support: NotRequired[bool]
    dns_support: NotRequired[bool]
    security_group_referencing_support: NotRequired[bool]
    routing_policy_direction: NotRequired[RoutingPolicyDirectionOrStr]
    routing_policy: NotRequired[str]
    peer_edge_locations: NotRequired[list[str]]
    attachment_id: NotRequired[str]
    routing_policy_association_details: NotRequired[list[RoutingPolicyAssociationDetailDict]]
