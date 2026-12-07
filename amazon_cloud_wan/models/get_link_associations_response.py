from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .link_association import LinkAssociation, LinkAssociationDict


class GetLinkAssociationsResponse(SdkBaseModel):
    link_associations: Optional[list[LinkAssociation]] = Field(default=UNSET, alias="LinkAssociations")
    """The link associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GetLinkAssociationsResponseDict(TypedDict):
    link_associations: NotRequired[list[LinkAssociationDict]]
    next_token: NotRequired[str]
