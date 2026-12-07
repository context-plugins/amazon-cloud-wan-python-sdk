from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_resource_count import NetworkResourceCount, NetworkResourceCountDict


class GetNetworkResourceCountsResponse(SdkBaseModel):
    network_resource_counts: Optional[list[NetworkResourceCount]] = Field(default=UNSET, alias="NetworkResourceCounts")
    """The count of resources."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GetNetworkResourceCountsResponseDict(TypedDict):
    network_resource_counts: NotRequired[list[NetworkResourceCountDict]]
    next_token: NotRequired[str]
