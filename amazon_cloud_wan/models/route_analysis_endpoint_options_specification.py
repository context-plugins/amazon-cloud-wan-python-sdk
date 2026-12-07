from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteAnalysisEndpointOptionsSpecification(SdkBaseModel):
    transit_gateway_attachment_arn: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentArn")
    """The ARN of the transit gateway attachment."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The IP address."""


class RouteAnalysisEndpointOptionsSpecificationDict(TypedDict):
    transit_gateway_attachment_arn: NotRequired[str]
    ip_address: NotRequired[str]
