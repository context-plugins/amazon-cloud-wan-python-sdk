from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .core_network_network_function_group_identifier import (
    CoreNetworkNetworkFunctionGroupIdentifier,
    CoreNetworkNetworkFunctionGroupIdentifierDict,
)
from .core_network_segment_edge_identifier import CoreNetworkSegmentEdgeIdentifier, CoreNetworkSegmentEdgeIdentifierDict


class RouteTableIdentifier(SdkBaseModel):
    transit_gateway_route_table_arn: Optional[str] = Field(default=UNSET, alias="TransitGatewayRouteTableArn")
    """The ARN of the transit gateway route table for the attachment request. For example,
    "TransitGatewayRouteTableArn":
    "arn:aws:ec2:us-west-2:123456789012:transit-gateway-route-table/tgw-rtb-9876543210123456"."""

    core_network_segment_edge: Optional[CoreNetworkSegmentEdgeIdentifier] = Field(
        default=UNSET, alias="CoreNetworkSegmentEdge"
    )
    core_network_network_function_group: Optional[CoreNetworkNetworkFunctionGroupIdentifier] = Field(
        default=UNSET, alias="CoreNetworkNetworkFunctionGroup"
    )


class RouteTableIdentifierDict(TypedDict):
    transit_gateway_route_table_arn: NotRequired[str]
    core_network_segment_edge: NotRequired[CoreNetworkSegmentEdgeIdentifierDict]
    core_network_network_function_group: NotRequired[CoreNetworkNetworkFunctionGroupIdentifierDict]
