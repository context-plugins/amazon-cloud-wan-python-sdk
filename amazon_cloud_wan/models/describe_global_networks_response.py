from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .global_network import GlobalNetwork, GlobalNetworkDict


class DescribeGlobalNetworksResponse(SdkBaseModel):
    global_networks: Optional[list[GlobalNetwork]] = Field(default=UNSET, alias="GlobalNetworks")
    """Information about the global networks."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class DescribeGlobalNetworksResponseDict(TypedDict):
    global_networks: NotRequired[list[GlobalNetworkDict]]
    next_token: NotRequired[str]
