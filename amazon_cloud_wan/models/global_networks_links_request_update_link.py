from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bandwidth import Bandwidth, BandwidthDict


class GlobalNetworksLinksRequestUpdateLink(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the link. Constraints: Maximum length of 256 characters."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of the link. Constraints: Maximum length of 128 characters."""

    bandwidth: Optional[Bandwidth] = Field(default=UNSET, alias="Bandwidth")
    provider: Optional[str] = Field(default=UNSET, alias="Provider")
    """The provider of the link. Constraints: Maximum length of 128 characters."""


class GlobalNetworksLinksRequestUpdateLinkDict(TypedDict):
    description: NotRequired[str]
    type_: NotRequired[str]
    bandwidth: NotRequired[BandwidthDict]
    provider: NotRequired[str]
