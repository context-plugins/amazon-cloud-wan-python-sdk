from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device import Device, DeviceDict


class GetDevicesResponse(SdkBaseModel):
    devices: Optional[list[Device]] = Field(default=UNSET, alias="Devices")
    """The devices."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GetDevicesResponseDict(TypedDict):
    devices: NotRequired[list[DeviceDict]]
    next_token: NotRequired[str]
