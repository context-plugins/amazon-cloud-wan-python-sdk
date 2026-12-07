from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .connect_peer_configuration import ConnectPeerConfiguration, ConnectPeerConfigurationDict
from .connect_peer_error import ConnectPeerError, ConnectPeerErrorDict
from .enums.state_aws_network_manager_connect_peers_api import StateAwsNetworkManagerConnectPeersApiOrStr
from .tag_model import TagModel, TagModelDict


class ConnectPeer(SdkBaseModel):
    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of a core network."""

    connect_attachment_id: Optional[str] = Field(default=UNSET, alias="ConnectAttachmentId")
    """The ID of the attachment to connect."""

    connect_peer_id: Optional[str] = Field(default=UNSET, alias="ConnectPeerId")
    """The ID of the Connect peer."""

    edge_location: Optional[str] = Field(default=UNSET, alias="EdgeLocation")
    """The Connect peer Regions where edges are located."""

    state: Optional[StateAwsNetworkManagerConnectPeersApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the Connect peer."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the Connect peer was created."""

    configuration: Optional[ConnectPeerConfiguration] = Field(default=UNSET, alias="Configuration")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The list of key-value tags associated with the Connect peer."""

    subnet_arn: Optional[str] = Field(default=UNSET, alias="SubnetArn")
    """The subnet ARN for the Connect peer. This only applies only when the protocol is NO_ENCAP."""

    last_modification_errors: Optional[list[ConnectPeerError]] = Field(default=UNSET, alias="LastModificationErrors")
    """Describes the error associated with the attachment request."""


class ConnectPeerDict(TypedDict):
    core_network_id: NotRequired[str]
    connect_attachment_id: NotRequired[str]
    connect_peer_id: NotRequired[str]
    edge_location: NotRequired[str]
    state: NotRequired[StateAwsNetworkManagerConnectPeersApiOrStr]
    created_at: NotRequired[RFC3339DateTime]
    configuration: NotRequired[ConnectPeerConfigurationDict]
    tags: NotRequired[list[TagModelDict]]
    subnet_arn: NotRequired[str]
    last_modification_errors: NotRequired[list[ConnectPeerErrorDict]]
