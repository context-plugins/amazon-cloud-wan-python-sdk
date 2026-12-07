from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkRouteDestination(SdkBaseModel):
    core_network_attachment_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkAttachmentId")
    """The ID of a core network attachment."""

    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the transit gateway attachment."""

    segment_name: Optional[str] = Field(default=UNSET, alias="SegmentName")
    """The name of the segment."""

    network_function_group_name: Optional[str] = Field(default=UNSET, alias="NetworkFunctionGroupName")
    """The network function group name associated with the destination."""

    edge_location: Optional[str] = Field(default=UNSET, alias="EdgeLocation")
    """The edge location for the network destination."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The resource type."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""


class NetworkRouteDestinationDict(TypedDict):
    core_network_attachment_id: NotRequired[str]
    transit_gateway_attachment_id: NotRequired[str]
    segment_name: NotRequired[str]
    network_function_group_name: NotRequired[str]
    edge_location: NotRequired[str]
    resource_type: NotRequired[str]
    resource_id: NotRequired[str]
