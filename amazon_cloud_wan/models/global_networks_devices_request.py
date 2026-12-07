from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_location import AwsLocation, AwsLocationDict
from .location import Location, LocationDict
from .tag_model import TagModel, TagModelDict


class GlobalNetworksDevicesRequest(SdkBaseModel):
    aws_location: Optional[AwsLocation] = Field(default=UNSET, alias="AWSLocation")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the device. Constraints: Maximum length of 256 characters."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of the device."""

    vendor: Optional[str] = Field(default=UNSET, alias="Vendor")
    """The vendor of the device. Constraints: Maximum length of 128 characters."""

    model: Optional[str] = Field(default=UNSET, alias="Model")
    """The model of the device. Constraints: Maximum length of 128 characters."""

    serial_number: Optional[str] = Field(default=UNSET, alias="SerialNumber")
    """The serial number of the device. Constraints: Maximum length of 128 characters."""

    location: Optional[Location] = Field(default=UNSET, alias="Location")
    site_id: Optional[str] = Field(default=UNSET, alias="SiteId")
    """The ID of the site."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to apply to the resource during creation."""


class GlobalNetworksDevicesRequestDict(TypedDict):
    aws_location: NotRequired[AwsLocationDict]
    description: NotRequired[str]
    type_: NotRequired[str]
    vendor: NotRequired[str]
    model: NotRequired[str]
    serial_number: NotRequired[str]
    location: NotRequired[LocationDict]
    site_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
