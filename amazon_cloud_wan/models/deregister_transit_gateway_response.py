from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_registration import TransitGatewayRegistration, TransitGatewayRegistrationDict


class DeregisterTransitGatewayResponse(SdkBaseModel):
    transit_gateway_registration: Optional[TransitGatewayRegistration] = Field(
        default=UNSET, alias="TransitGatewayRegistration"
    )


class DeregisterTransitGatewayResponseDict(TypedDict):
    transit_gateway_registration: NotRequired[TransitGatewayRegistrationDict]
