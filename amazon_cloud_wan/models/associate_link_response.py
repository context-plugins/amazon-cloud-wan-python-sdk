from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .link_association import LinkAssociation, LinkAssociationDict


class AssociateLinkResponse(SdkBaseModel):
    link_association: Optional[LinkAssociation] = Field(default=UNSET, alias="LinkAssociation")


class AssociateLinkResponseDict(TypedDict):
    link_association: NotRequired[LinkAssociationDict]
