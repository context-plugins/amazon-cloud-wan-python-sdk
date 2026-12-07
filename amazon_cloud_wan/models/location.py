from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Location(SdkBaseModel):
    address: Optional[str] = Field(default=UNSET, alias="Address")
    """The physical address."""

    latitude: Optional[str] = Field(default=UNSET, alias="Latitude")
    """The latitude."""

    longitude: Optional[str] = Field(default=UNSET, alias="Longitude")
    """The longitude."""


class LocationDict(TypedDict):
    address: NotRequired[str]
    latitude: NotRequired[str]
    longitude: NotRequired[str]
