from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GlobalNetworksLinkAssociationsRequest(SdkBaseModel):
    device_id: str = Field(alias="DeviceId")
    """The ID of the device."""

    link_id: str = Field(alias="LinkId")
    """The ID of the link."""


class GlobalNetworksLinkAssociationsRequestDict(TypedDict):
    device_id: str
    link_id: str
