from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_aws_network_manager_transit_gateway_registrations_api import (
    CodeAwsNetworkManagerTransitGatewayRegistrationsApiOrStr,
)


class TransitGatewayRegistrationStateReason(SdkBaseModel):
    code: Optional[CodeAwsNetworkManagerTransitGatewayRegistrationsApiOrStr] = Field(default=UNSET, alias="Code")
    """The code for the state reason."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message for the state reason."""


class TransitGatewayRegistrationStateReasonDict(TypedDict):
    code: NotRequired[CodeAwsNetworkManagerTransitGatewayRegistrationsApiOrStr]
    message: NotRequired[str]
