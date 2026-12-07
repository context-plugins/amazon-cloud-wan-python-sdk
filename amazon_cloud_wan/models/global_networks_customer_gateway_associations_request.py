from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalNetworksCustomerGatewayAssociationsRequest(SdkBaseModel):
    customer_gateway_arn: str = Field(alias="CustomerGatewayArn")
    """The Amazon Resource Name (ARN) of the customer gateway."""

    device_id: str = Field(alias="DeviceId")
    """The ID of the device."""

    link_id: Optional[str] = Field(default=UNSET, alias="LinkId")
    """The ID of the link."""


class GlobalNetworksCustomerGatewayAssociationsRequestDict(TypedDict):
    customer_gateway_arn: str
    device_id: str
    link_id: NotRequired[str]
