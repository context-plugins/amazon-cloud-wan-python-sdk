from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prefix_list_association import PrefixListAssociation, PrefixListAssociationDict


class ListCoreNetworkPrefixListAssociationsResponse(SdkBaseModel):
    prefix_list_associations: Optional[list[PrefixListAssociation]] = Field(
        default=UNSET, alias="PrefixListAssociations"
    )
    """The list of prefix list associations for the core network."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ListCoreNetworkPrefixListAssociationsResponseDict(TypedDict):
    prefix_list_associations: NotRequired[list[PrefixListAssociationDict]]
    next_token: NotRequired[str]
