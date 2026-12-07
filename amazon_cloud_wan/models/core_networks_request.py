from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CoreNetworksRequest(SdkBaseModel):
    global_network_id: str = Field(alias="GlobalNetworkId")
    """The ID of the global network that a core network will be a part of."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of a core network."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Key-value tags associated with a core network request."""

    policy_document: Optional[str] = Field(default=UNSET, alias="PolicyDocument")
    """The policy document for creating a core network."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The client token associated with a core network request."""


class CoreNetworksRequestDict(TypedDict):
    global_network_id: str
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    policy_document: NotRequired[str]
    client_token: NotRequired[str]
