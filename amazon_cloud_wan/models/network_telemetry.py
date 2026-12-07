from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_health import ConnectionHealth, ConnectionHealthDict


class NetworkTelemetry(SdkBaseModel):
    registered_gateway_arn: Optional[str] = Field(default=UNSET, alias="RegisteredGatewayArn")
    """The ARN of the gateway."""

    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of a core network."""

    aws_region: Optional[str] = Field(default=UNSET, alias="AwsRegion")
    """The Amazon Web Services Region."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The resource type."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The ARN of the resource."""

    address: Optional[str] = Field(default=UNSET, alias="Address")
    """The address."""

    health: Optional[ConnectionHealth] = Field(default=UNSET, alias="Health")


class NetworkTelemetryDict(TypedDict):
    registered_gateway_arn: NotRequired[str]
    core_network_id: NotRequired[str]
    aws_region: NotRequired[str]
    account_id: NotRequired[str]
    resource_type: NotRequired[str]
    resource_id: NotRequired[str]
    resource_arn: NotRequired[str]
    address: NotRequired[str]
    health: NotRequired[ConnectionHealthDict]
