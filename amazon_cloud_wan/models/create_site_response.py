from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .site import Site, SiteDict


class CreateSiteResponse(SdkBaseModel):
    site: Optional[Site] = Field(default=UNSET, alias="Site")


class CreateSiteResponseDict(TypedDict):
    site: NotRequired[SiteDict]
