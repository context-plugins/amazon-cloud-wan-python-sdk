from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoutingInformationNextHop(SdkBaseModel):
    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The IP address of the next hop."""

    core_network_attachment_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkAttachmentId")
    """The ID of the core network attachment for the next hop."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource for the next hop."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of resource for the next hop."""

    segment_name: Optional[str] = Field(default=UNSET, alias="SegmentName")
    """The name of the segment for the next hop."""

    edge_location: Optional[str] = Field(default=UNSET, alias="EdgeLocation")
    """The edge location for the next hop."""


class RoutingInformationNextHopDict(TypedDict):
    ip_address: NotRequired[str]
    core_network_attachment_id: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    segment_name: NotRequired[str]
    edge_location: NotRequired[str]
