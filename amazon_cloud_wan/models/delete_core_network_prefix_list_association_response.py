from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteCoreNetworkPrefixListAssociationResponse(SdkBaseModel):
    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of the core network from which the prefix list association was deleted."""

    prefix_list_arn: Optional[str] = Field(default=UNSET, alias="PrefixListArn")
    """The ARN of the prefix list that was disassociated from the core network."""


class DeleteCoreNetworkPrefixListAssociationResponseDict(TypedDict):
    core_network_id: NotRequired[str]
    prefix_list_arn: NotRequired[str]
