from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bgp_options import BgpOptions, BgpOptionsDict
from .tag_model import TagModel, TagModelDict


class ConnectPeersRequest(SdkBaseModel):
    connect_attachment_id: str = Field(alias="ConnectAttachmentId")
    """The ID of the connection attachment."""

    core_network_address: Optional[str] = Field(default=UNSET, alias="CoreNetworkAddress")
    """A Connect peer core network address. This only applies only when the protocol is GRE."""

    peer_address: str = Field(alias="PeerAddress")
    """The Connect peer address."""

    bgp_options: Optional[BgpOptions] = Field(default=UNSET, alias="BgpOptions")
    inside_cidr_blocks: Optional[list[str]] = Field(default=UNSET, alias="InsideCidrBlocks")
    """The inside IP addresses used for BGP peering."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the peer request."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The client token associated with the request."""

    subnet_arn: Optional[str] = Field(default=UNSET, alias="SubnetArn")
    """The subnet ARN for the Connect peer. This only applies only when the protocol is NO_ENCAP."""


class ConnectPeersRequestDict(TypedDict):
    connect_attachment_id: str
    core_network_address: NotRequired[str]
    peer_address: str
    bgp_options: NotRequired[BgpOptionsDict]
    inside_cidr_blocks: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
    client_token: NotRequired[str]
    subnet_arn: NotRequired[str]
