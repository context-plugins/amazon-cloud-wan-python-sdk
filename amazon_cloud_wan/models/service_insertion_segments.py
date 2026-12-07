from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceInsertionSegments(SdkBaseModel):
    send_via: Optional[list[str]] = Field(default=UNSET, alias="SendVia")
    """The list of segments associated with the send-via action."""

    send_to: Optional[list[str]] = Field(default=UNSET, alias="SendTo")
    """The list of segments associated with the send-to action."""


class ServiceInsertionSegmentsDict(TypedDict):
    send_via: NotRequired[list[str]]
    send_to: NotRequired[list[str]]
