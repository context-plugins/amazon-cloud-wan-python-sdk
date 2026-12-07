from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.connect_peer_state import ConnectPeerStateOrStr
from .tag_model import TagModel, TagModelDict


class ConnectPeerSummary(SdkBaseModel):
    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of a core network."""

    connect_attachment_id: Optional[str] = Field(default=UNSET, alias="ConnectAttachmentId")
    """The ID of a Connect peer attachment."""

    connect_peer_id: Optional[str] = Field(default=UNSET, alias="ConnectPeerId")
    """The ID of a Connect peer."""

    edge_location: Optional[str] = Field(default=UNSET, alias="EdgeLocation")
    """The Region where the edge is located."""

    connect_peer_state: Optional[ConnectPeerStateOrStr] = Field(default=UNSET, alias="ConnectPeerState")
    """The state of a Connect peer."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when a Connect peer was created."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The list of key-value tags associated with the Connect peer summary."""

    subnet_arn: Optional[str] = Field(default=UNSET, alias="SubnetArn")
    """The subnet ARN for the Connect peer summary."""


class ConnectPeerSummaryDict(TypedDict):
    core_network_id: NotRequired[str]
    connect_attachment_id: NotRequired[str]
    connect_peer_id: NotRequired[str]
    edge_location: NotRequired[str]
    connect_peer_state: NotRequired[ConnectPeerStateOrStr]
    created_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
    subnet_arn: NotRequired[str]
