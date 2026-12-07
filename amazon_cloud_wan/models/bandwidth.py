from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Bandwidth(SdkBaseModel):
    upload_speed: Optional[int] = Field(default=UNSET, alias="UploadSpeed")
    """Upload speed in Mbps."""

    download_speed: Optional[int] = Field(default=UNSET, alias="DownloadSpeed")
    """Download speed in Mbps."""


class BandwidthDict(TypedDict):
    upload_speed: NotRequired[int]
    download_speed: NotRequired[int]
