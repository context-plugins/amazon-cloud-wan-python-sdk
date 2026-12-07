from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.link_association_state import LinkAssociationStateOrStr


class LinkAssociation(SdkBaseModel):
    global_network_id: Optional[str] = Field(default=UNSET, alias="GlobalNetworkId")
    """The ID of the global network."""

    device_id: Optional[str] = Field(default=UNSET, alias="DeviceId")
    """The device ID for the link association."""

    link_id: Optional[str] = Field(default=UNSET, alias="LinkId")
    """The ID of the link."""

    link_association_state: Optional[LinkAssociationStateOrStr] = Field(default=UNSET, alias="LinkAssociationState")
    """The state of the association."""


class LinkAssociationDict(TypedDict):
    global_network_id: NotRequired[str]
    device_id: NotRequired[str]
    link_id: NotRequired[str]
    link_association_state: NotRequired[LinkAssociationStateOrStr]
