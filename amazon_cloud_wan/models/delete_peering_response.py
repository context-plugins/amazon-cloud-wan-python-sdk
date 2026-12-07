from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .peering import Peering, PeeringDict


class DeletePeeringResponse(SdkBaseModel):
    peering: Optional[Peering] = Field(default=UNSET, alias="Peering")


class DeletePeeringResponseDict(TypedDict):
    peering: NotRequired[PeeringDict]
