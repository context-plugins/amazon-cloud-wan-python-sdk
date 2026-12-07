from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_connect_peer_association import (
    TransitGatewayConnectPeerAssociation,
    TransitGatewayConnectPeerAssociationDict,
)


class DisassociateTransitGatewayConnectPeerResponse(SdkBaseModel):
    transit_gateway_connect_peer_association: Optional[TransitGatewayConnectPeerAssociation] = Field(
        default=UNSET, alias="TransitGatewayConnectPeerAssociation"
    )


class DisassociateTransitGatewayConnectPeerResponseDict(TypedDict):
    transit_gateway_connect_peer_association: NotRequired[TransitGatewayConnectPeerAssociationDict]
