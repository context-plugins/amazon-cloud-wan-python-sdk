from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GlobalNetworksNetworkResourcesMetadataRequest(SdkBaseModel):
    metadata: dict[str, str] = Field(alias="Metadata")
    """The resource metadata."""


class GlobalNetworksNetworkResourcesMetadataRequestDict(TypedDict):
    metadata: dict[str, str]
