from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoreNetworkSegmentEdgeIdentifier(SdkBaseModel):
    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of a core network."""

    segment_name: Optional[str] = Field(default=UNSET, alias="SegmentName")
    """The name of the segment edge."""

    edge_location: Optional[str] = Field(default=UNSET, alias="EdgeLocation")
    """The Region where the segment edge is located."""


class CoreNetworkSegmentEdgeIdentifierDict(TypedDict):
    core_network_id: NotRequired[str]
    segment_name: NotRequired[str]
    edge_location: NotRequired[str]
