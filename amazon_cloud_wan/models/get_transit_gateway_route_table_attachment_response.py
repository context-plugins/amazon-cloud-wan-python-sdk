from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_route_table_attachment import (
    TransitGatewayRouteTableAttachment,
    TransitGatewayRouteTableAttachmentDict,
)


class GetTransitGatewayRouteTableAttachmentResponse(SdkBaseModel):
    transit_gateway_route_table_attachment: Optional[TransitGatewayRouteTableAttachment] = Field(
        default=UNSET, alias="TransitGatewayRouteTableAttachment"
    )


class GetTransitGatewayRouteTableAttachmentResponseDict(TypedDict):
    transit_gateway_route_table_attachment: NotRequired[TransitGatewayRouteTableAttachmentDict]
