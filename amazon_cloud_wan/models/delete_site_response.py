from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .site import Site, SiteDict


class DeleteSiteResponse(SdkBaseModel):
    site: Optional[Site] = Field(default=UNSET, alias="Site")


class DeleteSiteResponseDict(TypedDict):
    site: NotRequired[SiteDict]
