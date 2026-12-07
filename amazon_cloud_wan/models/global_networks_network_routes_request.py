from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_global_networks_network_routes_request import StateGlobalNetworksNetworkRoutesRequestOrStr
from .enums.type_global_networks_network_routes_request import TypeGlobalNetworksNetworkRoutesRequestOrStr
from .route_table_identifier import RouteTableIdentifier, RouteTableIdentifierDict


class GlobalNetworksNetworkRoutesRequest(SdkBaseModel):
    route_table_identifier: RouteTableIdentifier = Field(alias="RouteTableIdentifier")
    exact_cidr_matches: Optional[list[str]] = Field(default=UNSET, alias="ExactCidrMatches")
    """An exact CIDR block."""

    longest_prefix_matches: Optional[list[str]] = Field(default=UNSET, alias="LongestPrefixMatches")
    """The most specific route that matches the traffic (longest prefix match)."""

    subnet_of_matches: Optional[list[str]] = Field(default=UNSET, alias="SubnetOfMatches")
    """The routes with a subnet that match the specified CIDR filter."""

    supernet_of_matches: Optional[list[str]] = Field(default=UNSET, alias="SupernetOfMatches")
    """The routes with a CIDR that encompasses the CIDR filter. Example: If you specify 10.0.1.0/30, then the result
    returns 10.0.1.0/29."""

    prefix_list_ids: Optional[list[str]] = Field(default=UNSET, alias="PrefixListIds")
    """The IDs of the prefix lists."""

    states: Optional[list[StateGlobalNetworksNetworkRoutesRequestOrStr]] = Field(default=UNSET, alias="States")
    """The route states."""

    types: Optional[list[TypeGlobalNetworksNetworkRoutesRequestOrStr]] = Field(default=UNSET, alias="Types")
    """The route types."""

    destination_filters: Optional[dict[str, Any]] = Field(default=UNSET, alias="DestinationFilters")
    """Filter by route table destination. Possible Values: TRANSIT_GATEWAY_ATTACHMENT_ID, RESOURCE_ID, or
    RESOURCE_TYPE."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GlobalNetworksNetworkRoutesRequestDict(TypedDict):
    route_table_identifier: RouteTableIdentifierDict
    exact_cidr_matches: NotRequired[list[str]]
    longest_prefix_matches: NotRequired[list[str]]
    subnet_of_matches: NotRequired[list[str]]
    supernet_of_matches: NotRequired[list[str]]
    prefix_list_ids: NotRequired[list[str]]
    states: NotRequired[list[StateGlobalNetworksNetworkRoutesRequestOrStr]]
    types: NotRequired[list[TypeGlobalNetworksNetworkRoutesRequestOrStr]]
    destination_filters: NotRequired[dict[str, Any]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
