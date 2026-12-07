from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .relationship import Relationship, RelationshipDict


class GetNetworkResourceRelationshipsResponse(SdkBaseModel):
    relationships: Optional[list[Relationship]] = Field(default=UNSET, alias="Relationships")
    """The resource relationships."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GetNetworkResourceRelationshipsResponseDict(TypedDict):
    relationships: NotRequired[list[RelationshipDict]]
    next_token: NotRequired[str]
