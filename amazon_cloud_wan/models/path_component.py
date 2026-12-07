from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_resource_summary import NetworkResourceSummary, NetworkResourceSummaryDict


class PathComponent(SdkBaseModel):
    sequence: Optional[int] = Field(default=UNSET, alias="Sequence")
    """The sequence number in the path. The destination is 0."""

    resource: Optional[NetworkResourceSummary] = Field(default=UNSET, alias="Resource")
    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """The destination CIDR block in the route table."""


class PathComponentDict(TypedDict):
    sequence: NotRequired[int]
    resource: NotRequired[NetworkResourceSummaryDict]
    destination_cidr_block: NotRequired[str]
