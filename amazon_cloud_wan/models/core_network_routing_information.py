from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_information_next_hop import RoutingInformationNextHop, RoutingInformationNextHopDict


class CoreNetworkRoutingInformation(SdkBaseModel):
    prefix: Optional[str] = Field(default=UNSET, alias="Prefix")
    """The IP prefix for the route."""

    next_hop: Optional[RoutingInformationNextHop] = Field(default=UNSET, alias="NextHop")
    local_preference: Optional[str] = Field(default=UNSET, alias="LocalPreference")
    """The BGP local preference value for the route."""

    med: Optional[str] = Field(default=UNSET, alias="Med")
    """The BGP Multi-Exit Discriminator (MED) value for the route."""

    as_path: Optional[list[str]] = Field(default=UNSET, alias="AsPath")
    """The BGP AS path for the route."""

    communities: Optional[list[str]] = Field(default=UNSET, alias="Communities")
    """The BGP community values for the route."""


class CoreNetworkRoutingInformationDict(TypedDict):
    prefix: NotRequired[str]
    next_hop: NotRequired[RoutingInformationNextHopDict]
    local_preference: NotRequired[str]
    med: NotRequired[str]
    as_path: NotRequired[list[str]]
    communities: NotRequired[list[str]]
