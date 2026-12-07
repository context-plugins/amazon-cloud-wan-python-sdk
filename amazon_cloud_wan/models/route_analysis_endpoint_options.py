from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteAnalysisEndpointOptions(SdkBaseModel):
    transit_gateway_attachment_arn: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentArn")
    """The ARN of the transit gateway attachment."""

    transit_gateway_arn: Optional[str] = Field(default=UNSET, alias="TransitGatewayArn")
    """The ARN of the transit gateway."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The IP address."""


class RouteAnalysisEndpointOptionsDict(TypedDict):
    transit_gateway_attachment_arn: NotRequired[str]
    transit_gateway_arn: NotRequired[str]
    ip_address: NotRequired[str]
