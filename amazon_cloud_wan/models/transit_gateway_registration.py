from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_registration_state_reason import (
    TransitGatewayRegistrationStateReason,
    TransitGatewayRegistrationStateReasonDict,
)


class TransitGatewayRegistration(SdkBaseModel):
    global_network_id: Optional[str] = Field(default=UNSET, alias="GlobalNetworkId")
    """The ID of the global network."""

    transit_gateway_arn: Optional[str] = Field(default=UNSET, alias="TransitGatewayArn")
    """The Amazon Resource Name (ARN) of the transit gateway."""

    state: Optional[TransitGatewayRegistrationStateReason] = Field(default=UNSET, alias="State")


class TransitGatewayRegistrationDict(TypedDict):
    global_network_id: NotRequired[str]
    transit_gateway_arn: NotRequired[str]
    state: NotRequired[TransitGatewayRegistrationStateReasonDict]
