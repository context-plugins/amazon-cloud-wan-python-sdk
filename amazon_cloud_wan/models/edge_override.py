from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EdgeOverride(SdkBaseModel):
    edge_sets: Optional[list[list[str]]] = Field(default=UNSET, alias="EdgeSets")
    """The list of edge locations."""

    use_edge: Optional[str] = Field(default=UNSET, alias="UseEdge")
    """The edge that should be used when overriding the current edge order."""


class EdgeOverrideDict(TypedDict):
    edge_sets: NotRequired[list[list[str]]]
    use_edge: NotRequired[str]
