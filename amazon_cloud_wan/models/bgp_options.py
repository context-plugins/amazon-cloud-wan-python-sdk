from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BgpOptions(SdkBaseModel):
    peer_asn: Optional[int] = Field(default=UNSET, alias="PeerAsn")
    """The Peer ASN of the BGP."""


class BgpOptionsDict(TypedDict):
    peer_asn: NotRequired[int]
