from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .peering import Peering, PeeringDict


class TransitGatewayPeering(SdkBaseModel):
    peering: Optional[Peering] = Field(default=UNSET, alias="Peering")
    transit_gateway_arn: Optional[str] = Field(default=UNSET, alias="TransitGatewayArn")
    """The ARN of the transit gateway."""

    transit_gateway_peering_attachment_id: Optional[str] = Field(
        default=UNSET, alias="TransitGatewayPeeringAttachmentId"
    )
    """The ID of the transit gateway peering attachment."""


class TransitGatewayPeeringDict(TypedDict):
    peering: NotRequired[PeeringDict]
    transit_gateway_arn: NotRequired[str]
    transit_gateway_peering_attachment_id: NotRequired[str]
