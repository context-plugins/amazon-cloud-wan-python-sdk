from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class GlobalNetworksRequest(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the global network. Constraints: Maximum length of 256 characters."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to apply to the resource during creation."""


class GlobalNetworksRequestDict(TypedDict):
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
