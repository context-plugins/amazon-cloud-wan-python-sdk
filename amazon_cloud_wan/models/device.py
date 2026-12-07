from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .aws_location import AwsLocation, AwsLocationDict
from .enums.state_aws_network_manager_devices_api import StateAwsNetworkManagerDevicesApiOrStr
from .location import Location, LocationDict
from .tag_model import TagModel, TagModelDict


class Device(SdkBaseModel):
    device_id: Optional[str] = Field(default=UNSET, alias="DeviceId")
    """The ID of the device."""

    device_arn: Optional[str] = Field(default=UNSET, alias="DeviceArn")
    """The Amazon Resource Name (ARN) of the device."""

    global_network_id: Optional[str] = Field(default=UNSET, alias="GlobalNetworkId")
    """The ID of the global network."""

    aws_location: Optional[AwsLocation] = Field(default=UNSET, alias="AWSLocation")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the device."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The device type."""

    vendor: Optional[str] = Field(default=UNSET, alias="Vendor")
    """The device vendor."""

    model: Optional[str] = Field(default=UNSET, alias="Model")
    """The device model."""

    serial_number: Optional[str] = Field(default=UNSET, alias="SerialNumber")
    """The device serial number."""

    location: Optional[Location] = Field(default=UNSET, alias="Location")
    site_id: Optional[str] = Field(default=UNSET, alias="SiteId")
    """The site ID."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time that the site was created."""

    state: Optional[StateAwsNetworkManagerDevicesApiOrStr] = Field(default=UNSET, alias="State")
    """The device state."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the device."""


class DeviceDict(TypedDict):
    device_id: NotRequired[str]
    device_arn: NotRequired[str]
    global_network_id: NotRequired[str]
    aws_location: NotRequired[AwsLocationDict]
    description: NotRequired[str]
    type_: NotRequired[str]
    vendor: NotRequired[str]
    model: NotRequired[str]
    serial_number: NotRequired[str]
    location: NotRequired[LocationDict]
    site_id: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    state: NotRequired[StateAwsNetworkManagerDevicesApiOrStr]
    tags: NotRequired[list[TagModelDict]]
