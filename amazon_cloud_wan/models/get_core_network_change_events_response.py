from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .core_network_change_event import CoreNetworkChangeEvent, CoreNetworkChangeEventDict


class GetCoreNetworkChangeEventsResponse(SdkBaseModel):
    core_network_change_events: Optional[list[CoreNetworkChangeEvent]] = Field(
        default=UNSET, alias="CoreNetworkChangeEvents"
    )
    """The response to GetCoreNetworkChangeEventsRequest."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GetCoreNetworkChangeEventsResponseDict(TypedDict):
    core_network_change_events: NotRequired[list[CoreNetworkChangeEventDict]]
    next_token: NotRequired[str]
