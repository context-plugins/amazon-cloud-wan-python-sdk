from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_route_table_attachment import (
    TransitGatewayRouteTableAttachment,
    TransitGatewayRouteTableAttachmentDict,
)


class CreateTransitGatewayRouteTableAttachmentResponse(SdkBaseModel):
    transit_gateway_route_table_attachment: Optional[TransitGatewayRouteTableAttachment] = Field(
        default=UNSET, alias="TransitGatewayRouteTableAttachment"
    )


class CreateTransitGatewayRouteTableAttachmentResponseDict(TypedDict):
    transit_gateway_route_table_attachment: NotRequired[TransitGatewayRouteTableAttachmentDict]
