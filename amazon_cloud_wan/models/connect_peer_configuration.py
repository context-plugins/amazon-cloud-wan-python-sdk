from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connect_peer_bgp_configuration import ConnectPeerBgpConfiguration, ConnectPeerBgpConfigurationDict
from .enums.protocol import ProtocolOrStr


class ConnectPeerConfiguration(SdkBaseModel):
    core_network_address: Optional[str] = Field(default=UNSET, alias="CoreNetworkAddress")
    """The IP address of a core network."""

    peer_address: Optional[str] = Field(default=UNSET, alias="PeerAddress")
    """The IP address of the Connect peer."""

    inside_cidr_blocks: Optional[list[str]] = Field(default=UNSET, alias="InsideCidrBlocks")
    """The inside IP addresses used for a Connect peer configuration."""

    protocol: Optional[ProtocolOrStr] = Field(default=UNSET, alias="Protocol")
    """The protocol used for a Connect peer configuration."""

    bgp_configurations: Optional[list[ConnectPeerBgpConfiguration]] = Field(default=UNSET, alias="BgpConfigurations")
    """The Connect peer BGP configurations."""


class ConnectPeerConfigurationDict(TypedDict):
    core_network_address: NotRequired[str]
    peer_address: NotRequired[str]
    inside_cidr_blocks: NotRequired[list[str]]
    protocol: NotRequired[ProtocolOrStr]
    bgp_configurations: NotRequired[list[ConnectPeerBgpConfigurationDict]]
