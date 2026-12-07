from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectPeerBgpConfiguration(SdkBaseModel):
    core_network_asn: Optional[int] = Field(default=UNSET, alias="CoreNetworkAsn")
    """The ASN of the Coret Network."""

    peer_asn: Optional[int] = Field(default=UNSET, alias="PeerAsn")
    """The ASN of the Connect peer."""

    core_network_address: Optional[str] = Field(default=UNSET, alias="CoreNetworkAddress")
    """The address of a core network."""

    peer_address: Optional[str] = Field(default=UNSET, alias="PeerAddress")
    """The address of a core network Connect peer."""


class ConnectPeerBgpConfigurationDict(TypedDict):
    core_network_asn: NotRequired[int]
    peer_asn: NotRequired[int]
    core_network_address: NotRequired[str]
    peer_address: NotRequired[str]
