from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsLocation(SdkBaseModel):
    zone: Optional[str] = Field(default=UNSET, alias="Zone")
    """The Zone that the device is located in. Specify the ID of an Availability Zone, Local Zone, Wavelength Zone, or
    an Outpost."""

    subnet_arn: Optional[str] = Field(default=UNSET, alias="SubnetArn")
    """The Amazon Resource Name (ARN) of the subnet that the device is located in."""


class AwsLocationDict(TypedDict):
    zone: NotRequired[str]
    subnet_arn: NotRequired[str]
