from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkResourceSummary(SdkBaseModel):
    registered_gateway_arn: Optional[str] = Field(default=UNSET, alias="RegisteredGatewayArn")
    """The ARN of the gateway."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The ARN of the resource."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The resource type."""

    definition: Optional[str] = Field(default=UNSET, alias="Definition")
    """Information about the resource, in JSON format. Network Manager gets this information by describing the resource
    using its Describe API call."""

    name_tag: Optional[str] = Field(default=UNSET, alias="NameTag")
    """The value for the Name tag."""

    is_middlebox: Optional[bool] = Field(default=UNSET, alias="IsMiddlebox")
    """Indicates whether this is a middlebox appliance."""


class NetworkResourceSummaryDict(TypedDict):
    registered_gateway_arn: NotRequired[str]
    resource_arn: NotRequired[str]
    resource_type: NotRequired[str]
    definition: NotRequired[str]
    name_tag: NotRequired[str]
    is_middlebox: NotRequired[bool]
