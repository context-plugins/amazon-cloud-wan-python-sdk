from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .core_network_summary import CoreNetworkSummary, CoreNetworkSummaryDict


class ListCoreNetworksResponse(SdkBaseModel):
    core_networks: Optional[list[CoreNetworkSummary]] = Field(default=UNSET, alias="CoreNetworks")
    """Describes the list of core networks."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ListCoreNetworksResponseDict(TypedDict):
    core_networks: NotRequired[list[CoreNetworkSummaryDict]]
    next_token: NotRequired[str]
