from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state import StateOrStr


class ConnectPeerAssociation(SdkBaseModel):
    connect_peer_id: Optional[str] = Field(default=UNSET, alias="ConnectPeerId")
    """The ID of the Connect peer."""

    global_network_id: Optional[str] = Field(default=UNSET, alias="GlobalNetworkId")
    """The ID of the global network."""

    device_id: Optional[str] = Field(default=UNSET, alias="DeviceId")
    """The ID of the device to connect to."""

    link_id: Optional[str] = Field(default=UNSET, alias="LinkId")
    """The ID of the link."""

    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The state of the Connect peer association."""


class ConnectPeerAssociationDict(TypedDict):
    connect_peer_id: NotRequired[str]
    global_network_id: NotRequired[str]
    device_id: NotRequired[str]
    link_id: NotRequired[str]
    state: NotRequired[StateOrStr]
