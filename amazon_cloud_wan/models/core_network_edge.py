from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoreNetworkEdge(SdkBaseModel):
    edge_location: Optional[str] = Field(default=UNSET, alias="EdgeLocation")
    """The Region where a core network edge is located."""

    asn: Optional[int] = Field(default=UNSET, alias="Asn")
    """The ASN of a core network edge."""

    inside_cidr_blocks: Optional[list[str]] = Field(default=UNSET, alias="InsideCidrBlocks")
    """The inside IP addresses used for core network edges."""


class CoreNetworkEdgeDict(TypedDict):
    edge_location: NotRequired[str]
    asn: NotRequired[int]
    inside_cidr_blocks: NotRequired[list[str]]
