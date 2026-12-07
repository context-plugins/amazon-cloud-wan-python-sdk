from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PrefixListAssociation(SdkBaseModel):
    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of the core network in the association."""

    prefix_list_arn: Optional[str] = Field(default=UNSET, alias="PrefixListArn")
    """The ARN of the prefix list in the association."""

    prefix_list_alias: Optional[str] = Field(default=UNSET, alias="PrefixListAlias")
    """The alias of the prefix list in the association."""


class PrefixListAssociationDict(TypedDict):
    core_network_id: NotRequired[str]
    prefix_list_arn: NotRequired[str]
    prefix_list_alias: NotRequired[str]
