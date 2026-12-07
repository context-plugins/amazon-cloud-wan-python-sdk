from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .core_network_routing_information import CoreNetworkRoutingInformation, CoreNetworkRoutingInformationDict


class ListCoreNetworkRoutingInformationResponse(SdkBaseModel):
    core_network_routing_information: Optional[list[CoreNetworkRoutingInformation]] = Field(
        default=UNSET, alias="CoreNetworkRoutingInformation"
    )
    """The list of routing information for the core network."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ListCoreNetworkRoutingInformationResponseDict(TypedDict):
    core_network_routing_information: NotRequired[list[CoreNetworkRoutingInformationDict]]
    next_token: NotRequired[str]
