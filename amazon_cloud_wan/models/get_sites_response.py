from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .site import Site, SiteDict


class GetSitesResponse(SdkBaseModel):
    sites: Optional[list[Site]] = Field(default=UNSET, alias="Sites")
    """The sites."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GetSitesResponseDict(TypedDict):
    sites: NotRequired[list[SiteDict]]
    next_token: NotRequired[str]
