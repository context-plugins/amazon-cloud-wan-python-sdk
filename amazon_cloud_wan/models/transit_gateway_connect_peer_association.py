from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_aws_network_manager_transit_gateway_connect_peer_associations_api import (
    StateAwsNetworkManagerTransitGatewayConnectPeerAssociationsApiOrStr,
)


class TransitGatewayConnectPeerAssociation(SdkBaseModel):
    transit_gateway_connect_peer_arn: Optional[str] = Field(default=UNSET, alias="TransitGatewayConnectPeerArn")
    """The Amazon Resource Name (ARN) of the transit gateway Connect peer."""

    global_network_id: Optional[str] = Field(default=UNSET, alias="GlobalNetworkId")
    """The ID of the global network."""

    device_id: Optional[str] = Field(default=UNSET, alias="DeviceId")
    """The ID of the device."""

    link_id: Optional[str] = Field(default=UNSET, alias="LinkId")
    """The ID of the link."""

    state: Optional[StateAwsNetworkManagerTransitGatewayConnectPeerAssociationsApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the association."""


class TransitGatewayConnectPeerAssociationDict(TypedDict):
    transit_gateway_connect_peer_arn: NotRequired[str]
    global_network_id: NotRequired[str]
    device_id: NotRequired[str]
    link_id: NotRequired[str]
    state: NotRequired[StateAwsNetworkManagerTransitGatewayConnectPeerAssociationsApiOrStr]
