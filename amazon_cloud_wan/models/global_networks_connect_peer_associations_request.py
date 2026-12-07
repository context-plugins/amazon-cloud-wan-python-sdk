from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalNetworksConnectPeerAssociationsRequest(SdkBaseModel):
    connect_peer_id: str = Field(alias="ConnectPeerId")
    """The ID of the Connect peer."""

    device_id: str = Field(alias="DeviceId")
    """The ID of the device."""

    link_id: Optional[str] = Field(default=UNSET, alias="LinkId")
    """The ID of the link."""


class GlobalNetworksConnectPeerAssociationsRequestDict(TypedDict):
    connect_peer_id: str
    device_id: str
    link_id: NotRequired[str]
