from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateNetworkResourceMetadataResponse(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The ARN of the resource."""

    metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="Metadata")
    """The updated resource metadata."""


class UpdateNetworkResourceMetadataResponseDict(TypedDict):
    resource_arn: NotRequired[str]
    metadata: NotRequired[dict[str, str]]
