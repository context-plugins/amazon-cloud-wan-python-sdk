from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device import Device, DeviceDict


class CreateDeviceResponse(SdkBaseModel):
    device: Optional[Device] = Field(default=UNSET, alias="Device")


class CreateDeviceResponseDict(TypedDict):
    device: NotRequired[DeviceDict]
