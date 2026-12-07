from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bandwidth import Bandwidth, BandwidthDict
from .tag_model import TagModel, TagModelDict


class GlobalNetworksLinksRequest(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the link. Constraints: Maximum length of 256 characters."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    r"""The type of the link. Constraints: Maximum length of 128 characters. Cannot include the following characters: |
    \ ^"""

    bandwidth: Bandwidth = Field(alias="Bandwidth")
    provider: Optional[str] = Field(default=UNSET, alias="Provider")
    r"""The provider of the link. Constraints: Maximum length of 128 characters. Cannot include the following
    characters: | \ ^"""

    site_id: str = Field(alias="SiteId")
    """The ID of the site."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to apply to the resource during creation."""


class GlobalNetworksLinksRequestDict(TypedDict):
    description: NotRequired[str]
    type_: NotRequired[str]
    bandwidth: BandwidthDict
    provider: NotRequired[str]
    site_id: str
    tags: NotRequired[list[TagModelDict]]
