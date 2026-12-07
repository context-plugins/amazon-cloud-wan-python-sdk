from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PrefixListRequest(SdkBaseModel):
    core_network_id: str = Field(alias="CoreNetworkId")
    """The ID of the core network to associate with the prefix list."""

    prefix_list_arn: str = Field(alias="PrefixListArn")
    """The ARN of the prefix list to associate with the core network."""

    prefix_list_alias: str = Field(alias="PrefixListAlias")
    """An optional alias for the prefix list association."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class PrefixListRequestDict(TypedDict):
    core_network_id: str
    prefix_list_arn: str
    prefix_list_alias: str
    client_token: NotRequired[str]
