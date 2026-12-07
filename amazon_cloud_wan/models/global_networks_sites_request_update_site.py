from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .location import Location, LocationDict


class GlobalNetworksSitesRequestUpdateSite(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of your site. Constraints: Maximum length of 256 characters."""

    location: Optional[Location] = Field(default=UNSET, alias="Location")


class GlobalNetworksSitesRequestUpdateSiteDict(TypedDict):
    description: NotRequired[str]
    location: NotRequired[LocationDict]
