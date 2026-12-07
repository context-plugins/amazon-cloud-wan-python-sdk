from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.routing_policy_direction_core_network_change_event_values import (
    RoutingPolicyDirectionCoreNetworkChangeEventValuesOrStr,
)
from .routing_policy_association_detail import RoutingPolicyAssociationDetail, RoutingPolicyAssociationDetailDict


class CoreNetworkChangeEventValues(SdkBaseModel):
    edge_location: Optional[str] = Field(default=UNSET, alias="EdgeLocation")
    """The edge location for the core network change event."""

    peer_edge_location: Optional[str] = Field(default=UNSET, alias="PeerEdgeLocation")
    """The edge location of the peer in a core network change event."""

    routing_policy_direction: Optional[RoutingPolicyDirectionCoreNetworkChangeEventValuesOrStr] = Field(
        default=UNSET, alias="RoutingPolicyDirection"
    )
    """The routing policy direction (inbound/outbound) in a core network change event."""

    segment_name: Optional[str] = Field(default=UNSET, alias="SegmentName")
    """The segment name if the change event is associated with a segment."""

    network_function_group_name: Optional[str] = Field(default=UNSET, alias="NetworkFunctionGroupName")
    """The changed network function group name."""

    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The ID of the attachment if the change event is associated with an attachment."""

    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """For a STATIC_ROUTE event, this is the IP address."""

    routing_policy_association_details: Optional[list[RoutingPolicyAssociationDetail]] = Field(
        default=UNSET, alias="RoutingPolicyAssociationDetails"
    )
    """The names of the routing policies and other association details in a core network change event."""


class CoreNetworkChangeEventValuesDict(TypedDict):
    edge_location: NotRequired[str]
    peer_edge_location: NotRequired[str]
    routing_policy_direction: NotRequired[RoutingPolicyDirectionCoreNetworkChangeEventValuesOrStr]
    segment_name: NotRequired[str]
    network_function_group_name: NotRequired[str]
    attachment_id: NotRequired[str]
    cidr: NotRequired[str]
    routing_policy_association_details: NotRequired[list[RoutingPolicyAssociationDetailDict]]
