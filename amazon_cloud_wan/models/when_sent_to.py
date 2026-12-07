from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WhenSentTo(SdkBaseModel):
    when_sent_to_segments_list: Optional[list[str]] = Field(default=UNSET, alias="WhenSentToSegmentsList")
    """The list of destination segments when the service insertion action is send-to."""


class WhenSentToDict(TypedDict):
    when_sent_to_segments_list: NotRequired[list[str]]
