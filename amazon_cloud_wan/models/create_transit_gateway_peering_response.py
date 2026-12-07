from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_peering import TransitGatewayPeering, TransitGatewayPeeringDict


class CreateTransitGatewayPeeringResponse(SdkBaseModel):
    transit_gateway_peering: Optional[TransitGatewayPeering] = Field(default=UNSET, alias="TransitGatewayPeering")


class CreateTransitGatewayPeeringResponseDict(TypedDict):
    transit_gateway_peering: NotRequired[TransitGatewayPeeringDict]
