from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoreNetworkSegment(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of a core network segment."""

    edge_locations: Optional[list[str]] = Field(default=UNSET, alias="EdgeLocations")
    """The Regions where the edges are located."""

    shared_segments: Optional[list[str]] = Field(default=UNSET, alias="SharedSegments")
    """The shared segments of a core network."""


class CoreNetworkSegmentDict(TypedDict):
    name: NotRequired[str]
    edge_locations: NotRequired[list[str]]
    shared_segments: NotRequired[list[str]]
