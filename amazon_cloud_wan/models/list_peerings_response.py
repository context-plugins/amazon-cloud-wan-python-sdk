from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .peering import Peering, PeeringDict


class ListPeeringsResponse(SdkBaseModel):
    peerings: Optional[list[Peering]] = Field(default=UNSET, alias="Peerings")
    """Lists the transit gateway peerings for the ListPeerings request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ListPeeringsResponseDict(TypedDict):
    peerings: NotRequired[list[PeeringDict]]
    next_token: NotRequired[str]
