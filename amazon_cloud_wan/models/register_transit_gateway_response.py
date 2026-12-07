from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_registration import TransitGatewayRegistration, TransitGatewayRegistrationDict


class RegisterTransitGatewayResponse(SdkBaseModel):
    transit_gateway_registration: Optional[TransitGatewayRegistration] = Field(
        default=UNSET, alias="TransitGatewayRegistration"
    )


class RegisterTransitGatewayResponseDict(TypedDict):
    transit_gateway_registration: NotRequired[TransitGatewayRegistrationDict]
