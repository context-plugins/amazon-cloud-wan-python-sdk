from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class GlobalNetworksConnectionsRequest(SdkBaseModel):
    device_id: str = Field(alias="DeviceId")
    """The ID of the first device in the connection."""

    connected_device_id: str = Field(alias="ConnectedDeviceId")
    """The ID of the second device in the connection."""

    link_id: Optional[str] = Field(default=UNSET, alias="LinkId")
    """The ID of the link for the first device."""

    connected_link_id: Optional[str] = Field(default=UNSET, alias="ConnectedLinkId")
    """The ID of the link for the second device."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the connection. Length Constraints: Maximum length of 256 characters."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to apply to the resource during creation."""


class GlobalNetworksConnectionsRequestDict(TypedDict):
    device_id: str
    connected_device_id: str
    link_id: NotRequired[str]
    connected_link_id: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
