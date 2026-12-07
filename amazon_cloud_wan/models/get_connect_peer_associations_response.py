from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connect_peer_association import ConnectPeerAssociation, ConnectPeerAssociationDict


class GetConnectPeerAssociationsResponse(SdkBaseModel):
    connect_peer_associations: Optional[list[ConnectPeerAssociation]] = Field(
        default=UNSET, alias="ConnectPeerAssociations"
    )
    """Displays a list of Connect peer associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GetConnectPeerAssociationsResponseDict(TypedDict):
    connect_peer_associations: NotRequired[list[ConnectPeerAssociationDict]]
    next_token: NotRequired[str]
