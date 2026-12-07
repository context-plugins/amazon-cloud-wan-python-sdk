from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoreNetworksCoreNetworkRoutingInformationRequest(SdkBaseModel):
    segment_name: str = Field(alias="SegmentName")
    """The name of the segment to filter routing information by."""

    edge_location: str = Field(alias="EdgeLocation")
    """The edge location to filter routing information by."""

    next_hop_filters: Optional[dict[str, Any]] = Field(default=UNSET, alias="NextHopFilters")
    """Filters to apply based on next hop information. Each filter value must exactly match the corresponding next hop
    value. Values for the same filter are joined with OR, and different filters are joined with AND. The following
    filters are supported: core-network-attachment-id: The ID of the core network attachment for the next hop, for
    example attachment-0123456789abcdef0. segment-name: The name of the segment for the next hop. edge-location: The
    edge location for the next hop, for example us-east-1. resource-id: The ID of the resource for the next hop.
    resource-type: The type of resource for the"""

    exact_prefix_matches: Optional[list[str]] = Field(default=UNSET, alias="ExactPrefixMatches")
    """Exact prefix values to match when filtering routing information."""

    longest_prefix_matches: Optional[list[str]] = Field(default=UNSET, alias="LongestPrefixMatches")
    """Filters routing information based on the longest prefix that matches each provided IP address."""

    subnet_of_matches: Optional[list[str]] = Field(default=UNSET, alias="SubnetOfMatches")
    """Prefix values to filter routing information whose prefix is a subnet of the prefixes provided."""

    supernet_of_matches: Optional[list[str]] = Field(default=UNSET, alias="SupernetOfMatches")
    """Prefix values to filter routing information whose prefix is a supernet of the prefixes provided."""

    local_preference_matches: Optional[list[str]] = Field(default=UNSET, alias="LocalPreferenceMatches")
    """Local preference values to match when filtering routing information."""

    exact_as_path_matches: Optional[list[str]] = Field(default=UNSET, alias="ExactAsPathMatches")
    """Exact AS path values to match when filtering routing information."""

    med_matches: Optional[list[str]] = Field(default=UNSET, alias="MedMatches")
    """Multi-Exit Discriminator (MED) values to match when filtering routing information."""

    community_matches: Optional[list[str]] = Field(default=UNSET, alias="CommunityMatches")
    """BGP community values to match when filtering routing information."""


class CoreNetworksCoreNetworkRoutingInformationRequestDict(TypedDict):
    segment_name: str
    edge_location: str
    next_hop_filters: NotRequired[dict[str, Any]]
    exact_prefix_matches: NotRequired[list[str]]
    longest_prefix_matches: NotRequired[list[str]]
    subnet_of_matches: NotRequired[list[str]]
    supernet_of_matches: NotRequired[list[str]]
    local_preference_matches: NotRequired[list[str]]
    exact_as_path_matches: NotRequired[list[str]]
    med_matches: NotRequired[list[str]]
    community_matches: NotRequired[list[str]]
