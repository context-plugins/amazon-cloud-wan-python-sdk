from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateCoreNetworkPrefixListAssociationResponse(SdkBaseModel):
    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of the core network associated with the prefix list."""

    prefix_list_arn: Optional[str] = Field(default=UNSET, alias="PrefixListArn")
    """The ARN of the prefix list that was associated with the core network."""

    prefix_list_alias: Optional[str] = Field(default=UNSET, alias="PrefixListAlias")
    """The alias of the prefix list association, if provided."""


class CreateCoreNetworkPrefixListAssociationResponseDict(TypedDict):
    core_network_id: NotRequired[str]
    prefix_list_arn: NotRequired[str]
    prefix_list_alias: NotRequired[str]
