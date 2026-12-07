from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connect_peer_summary import ConnectPeerSummary, ConnectPeerSummaryDict


class ListConnectPeersResponse(SdkBaseModel):
    connect_peers: Optional[list[ConnectPeerSummary]] = Field(default=UNSET, alias="ConnectPeers")
    """Describes the Connect peers."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ListConnectPeersResponseDict(TypedDict):
    connect_peers: NotRequired[list[ConnectPeerSummaryDict]]
    next_token: NotRequired[str]
