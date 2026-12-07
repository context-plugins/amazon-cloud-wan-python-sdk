from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connect_peer_association import ConnectPeerAssociation, ConnectPeerAssociationDict


class DisassociateConnectPeerResponse(SdkBaseModel):
    connect_peer_association: Optional[ConnectPeerAssociation] = Field(default=UNSET, alias="ConnectPeerAssociation")


class DisassociateConnectPeerResponseDict(TypedDict):
    connect_peer_association: NotRequired[ConnectPeerAssociationDict]
