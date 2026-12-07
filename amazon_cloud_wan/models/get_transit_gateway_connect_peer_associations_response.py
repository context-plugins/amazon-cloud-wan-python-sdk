from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_connect_peer_association import (
    TransitGatewayConnectPeerAssociation,
    TransitGatewayConnectPeerAssociationDict,
)


class GetTransitGatewayConnectPeerAssociationsResponse(SdkBaseModel):
    transit_gateway_connect_peer_associations: Optional[list[TransitGatewayConnectPeerAssociation]] = Field(
        default=UNSET, alias="TransitGatewayConnectPeerAssociations"
    )
    """Information about the transit gateway Connect peer associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use for the next page of results."""


class GetTransitGatewayConnectPeerAssociationsResponseDict(TypedDict):
    transit_gateway_connect_peer_associations: NotRequired[list[TransitGatewayConnectPeerAssociationDict]]
    next_token: NotRequired[str]
