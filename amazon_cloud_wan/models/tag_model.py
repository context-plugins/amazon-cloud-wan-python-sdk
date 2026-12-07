from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagModel(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The tag key. Constraints: Maximum length of 128 characters."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The tag value. Constraints: Maximum length of 256 characters."""


class TagModelDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
