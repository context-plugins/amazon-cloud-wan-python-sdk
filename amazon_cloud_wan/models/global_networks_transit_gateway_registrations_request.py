from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GlobalNetworksTransitGatewayRegistrationsRequest(SdkBaseModel):
    transit_gateway_arn: str = Field(alias="TransitGatewayArn")
    """The Amazon Resource Name (ARN) of the transit gateway."""


class GlobalNetworksTransitGatewayRegistrationsRequestDict(TypedDict):
    transit_gateway_arn: str
