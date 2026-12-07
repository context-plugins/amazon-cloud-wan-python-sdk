from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_aws_network_manager_connections_api import StateAwsNetworkManagerConnectionsApiOrStr
from .tag_model import TagModel, TagModelDict


class Connection(SdkBaseModel):
    connection_id: Optional[str] = Field(default=UNSET, alias="ConnectionId")
    """The ID of the connection."""

    connection_arn: Optional[str] = Field(default=UNSET, alias="ConnectionArn")
    """The Amazon Resource Name (ARN) of the connection."""

    global_network_id: Optional[str] = Field(default=UNSET, alias="GlobalNetworkId")
    """The ID of the global network."""

    device_id: Optional[str] = Field(default=UNSET, alias="DeviceId")
    """The ID of the first device in the connection."""

    connected_device_id: Optional[str] = Field(default=UNSET, alias="ConnectedDeviceId")
    """The ID of the second device in the connection."""

    link_id: Optional[str] = Field(default=UNSET, alias="LinkId")
    """The ID of the link for the first device in the connection."""

    connected_link_id: Optional[str] = Field(default=UNSET, alias="ConnectedLinkId")
    """The ID of the link for the second device in the connection."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the connection."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time that the connection was created."""

    state: Optional[StateAwsNetworkManagerConnectionsApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the connection."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the connection."""


class ConnectionDict(TypedDict):
    connection_id: NotRequired[str]
    connection_arn: NotRequired[str]
    global_network_id: NotRequired[str]
    device_id: NotRequired[str]
    connected_device_id: NotRequired[str]
    link_id: NotRequired[str]
    connected_link_id: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    state: NotRequired[StateAwsNetworkManagerConnectionsApiOrStr]
    tags: NotRequired[list[TagModelDict]]
