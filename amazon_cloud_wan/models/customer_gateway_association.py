from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_aws_network_manager_customer_gateway_associations_api import (
    StateAwsNetworkManagerCustomerGatewayAssociationsApiOrStr,
)


class CustomerGatewayAssociation(SdkBaseModel):
    customer_gateway_arn: Optional[str] = Field(default=UNSET, alias="CustomerGatewayArn")
    """The Amazon Resource Name (ARN) of the customer gateway."""

    global_network_id: Optional[str] = Field(default=UNSET, alias="GlobalNetworkId")
    """The ID of the global network."""

    device_id: Optional[str] = Field(default=UNSET, alias="DeviceId")
    """The ID of the device."""

    link_id: Optional[str] = Field(default=UNSET, alias="LinkId")
    """The ID of the link."""

    state: Optional[StateAwsNetworkManagerCustomerGatewayAssociationsApiOrStr] = Field(default=UNSET, alias="State")
    """The association state."""


class CustomerGatewayAssociationDict(TypedDict):
    customer_gateway_arn: NotRequired[str]
    global_network_id: NotRequired[str]
    device_id: NotRequired[str]
    link_id: NotRequired[str]
    state: NotRequired[StateAwsNetworkManagerCustomerGatewayAssociationsApiOrStr]
