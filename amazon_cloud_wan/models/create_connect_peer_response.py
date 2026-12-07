from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connect_peer import ConnectPeer, ConnectPeerDict


class CreateConnectPeerResponse(SdkBaseModel):
    connect_peer: Optional[ConnectPeer] = Field(default=UNSET, alias="ConnectPeer")


class CreateConnectPeerResponseDict(TypedDict):
    connect_peer: NotRequired[ConnectPeerDict]
