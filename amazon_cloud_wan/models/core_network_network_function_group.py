from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_insertion_segments import ServiceInsertionSegments, ServiceInsertionSegmentsDict


class CoreNetworkNetworkFunctionGroup(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the network function group."""

    edge_locations: Optional[list[str]] = Field(default=UNSET, alias="EdgeLocations")
    """The core network edge locations."""

    segments: Optional[ServiceInsertionSegments] = Field(default=UNSET, alias="Segments")


class CoreNetworkNetworkFunctionGroupDict(TypedDict):
    name: NotRequired[str]
    edge_locations: NotRequired[list[str]]
    segments: NotRequired[ServiceInsertionSegmentsDict]
