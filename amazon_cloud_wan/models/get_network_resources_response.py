from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_resource import NetworkResource, NetworkResourceDict


class GetNetworkResourcesResponse(SdkBaseModel):
    network_resources: Optional[list[NetworkResource]] = Field(default=UNSET, alias="NetworkResources")
    """The network resources."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GetNetworkResourcesResponseDict(TypedDict):
    network_resources: NotRequired[list[NetworkResourceDict]]
    next_token: NotRequired[str]
