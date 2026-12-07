from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .location import Location, LocationDict
from .tag_model import TagModel, TagModelDict


class GlobalNetworksSitesRequest(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of your site. Constraints: Maximum length of 256 characters."""

    location: Optional[Location] = Field(default=UNSET, alias="Location")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to apply to the resource during creation."""


class GlobalNetworksSitesRequestDict(TypedDict):
    description: NotRequired[str]
    location: NotRequired[LocationDict]
    tags: NotRequired[list[TagModelDict]]
