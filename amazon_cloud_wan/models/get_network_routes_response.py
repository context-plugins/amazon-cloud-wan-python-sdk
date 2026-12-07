from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .core_network_network_function_group_identifier import (
    CoreNetworkNetworkFunctionGroupIdentifier,
    CoreNetworkNetworkFunctionGroupIdentifierDict,
)
from .core_network_segment_edge_identifier import CoreNetworkSegmentEdgeIdentifier, CoreNetworkSegmentEdgeIdentifierDict
from .enums.route_table_type import RouteTableTypeOrStr
from .network_route import NetworkRoute, NetworkRouteDict


class GetNetworkRoutesResponse(SdkBaseModel):
    route_table_arn: Optional[str] = Field(default=UNSET, alias="RouteTableArn")
    """The ARN of the route table."""

    core_network_segment_edge: Optional[CoreNetworkSegmentEdgeIdentifier] = Field(
        default=UNSET, alias="CoreNetworkSegmentEdge"
    )
    core_network_network_function_group: Optional[CoreNetworkNetworkFunctionGroupIdentifier] = Field(
        default=UNSET, alias="CoreNetworkNetworkFunctionGroup"
    )
    route_table_type: Optional[RouteTableTypeOrStr] = Field(default=UNSET, alias="RouteTableType")
    """The route table type."""

    route_table_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RouteTableTimestamp")
    """The route table creation time."""

    network_routes: Optional[list[NetworkRoute]] = Field(default=UNSET, alias="NetworkRoutes")
    """The network routes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GetNetworkRoutesResponseDict(TypedDict):
    route_table_arn: NotRequired[str]
    core_network_segment_edge: NotRequired[CoreNetworkSegmentEdgeIdentifierDict]
    core_network_network_function_group: NotRequired[CoreNetworkNetworkFunctionGroupIdentifierDict]
    route_table_type: NotRequired[RouteTableTypeOrStr]
    route_table_timestamp: NotRequired[RFC3339DateTime]
    network_routes: NotRequired[list[NetworkRouteDict]]
    next_token: NotRequired[str]
