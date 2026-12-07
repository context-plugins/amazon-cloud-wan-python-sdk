from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_network_route import StateNetworkRouteOrStr
from .enums.type_network_route import TypeNetworkRouteOrStr
from .network_route_destination import NetworkRouteDestination, NetworkRouteDestinationDict


class NetworkRoute(SdkBaseModel):
    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """A unique identifier for the route, such as a CIDR block."""

    destinations: Optional[list[NetworkRouteDestination]] = Field(default=UNSET, alias="Destinations")
    """The destinations."""

    prefix_list_id: Optional[str] = Field(default=UNSET, alias="PrefixListId")
    """The ID of the prefix list."""

    state: Optional[StateNetworkRouteOrStr] = Field(default=UNSET, alias="State")
    """The route state. The possible values are active and blackhole."""

    type_: Optional[TypeNetworkRouteOrStr] = Field(default=UNSET, alias="Type")
    """The route type. The possible values are PROPAGATED, STATIC, and SYSTEM. A SYSTEM route is installed by the core
    network for the NAT CIDR block of an attachment's NAT rule."""


class NetworkRouteDict(TypedDict):
    destination_cidr_block: NotRequired[str]
    destinations: NotRequired[list[NetworkRouteDestinationDict]]
    prefix_list_id: NotRequired[str]
    state: NotRequired[StateNetworkRouteOrStr]
    type_: NotRequired[TypeNetworkRouteOrStr]
