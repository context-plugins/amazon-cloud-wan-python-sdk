from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalNetworksTransitGatewayConnectPeerAssociationsRequest(SdkBaseModel):
    transit_gateway_connect_peer_arn: str = Field(alias="TransitGatewayConnectPeerArn")
    """The Amazon Resource Name (ARN) of the Connect peer."""

    device_id: str = Field(alias="DeviceId")
    """The ID of the device."""

    link_id: Optional[str] = Field(default=UNSET, alias="LinkId")
    """The ID of the link."""


class GlobalNetworksTransitGatewayConnectPeerAssociationsRequestDict(TypedDict):
    transit_gateway_connect_peer_arn: str
    device_id: str
    link_id: NotRequired[str]
