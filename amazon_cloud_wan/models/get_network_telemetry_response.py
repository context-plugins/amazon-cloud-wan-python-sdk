from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_telemetry import NetworkTelemetry, NetworkTelemetryDict


class GetNetworkTelemetryResponse(SdkBaseModel):
    network_telemetry: Optional[list[NetworkTelemetry]] = Field(default=UNSET, alias="NetworkTelemetry")
    """The network telemetry."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GetNetworkTelemetryResponseDict(TypedDict):
    network_telemetry: NotRequired[list[NetworkTelemetryDict]]
    next_token: NotRequired[str]
