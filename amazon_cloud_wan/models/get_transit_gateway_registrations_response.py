from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_registration import TransitGatewayRegistration, TransitGatewayRegistrationDict


class GetTransitGatewayRegistrationsResponse(SdkBaseModel):
    transit_gateway_registrations: Optional[list[TransitGatewayRegistration]] = Field(
        default=UNSET, alias="TransitGatewayRegistrations"
    )
    """The transit gateway registrations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GetTransitGatewayRegistrationsResponseDict(TypedDict):
    transit_gateway_registrations: NotRequired[list[TransitGatewayRegistrationDict]]
    next_token: NotRequired[str]
