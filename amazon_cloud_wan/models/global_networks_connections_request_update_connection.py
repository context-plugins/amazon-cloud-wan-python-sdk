from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalNetworksConnectionsRequestUpdateConnection(SdkBaseModel):
    link_id: Optional[str] = Field(default=UNSET, alias="LinkId")
    """The ID of the link for the first device in the connection."""

    connected_link_id: Optional[str] = Field(default=UNSET, alias="ConnectedLinkId")
    """The ID of the link for the second device in the connection."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the connection. Length Constraints: Maximum length of 256 characters."""


class GlobalNetworksConnectionsRequestUpdateConnectionDict(TypedDict):
    link_id: NotRequired[str]
    connected_link_id: NotRequired[str]
    description: NotRequired[str]
