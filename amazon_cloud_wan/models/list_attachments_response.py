from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment import Attachment, AttachmentDict


class ListAttachmentsResponse(SdkBaseModel):
    attachments: Optional[list[Attachment]] = Field(default=UNSET, alias="Attachments")
    """Describes the list of attachments."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ListAttachmentsResponseDict(TypedDict):
    attachments: NotRequired[list[AttachmentDict]]
    next_token: NotRequired[str]
