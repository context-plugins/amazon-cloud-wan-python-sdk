from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_core_network_summary import StateCoreNetworkSummaryOrStr
from .tag_model import TagModel, TagModelDict


class CoreNetworkSummary(SdkBaseModel):
    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of a core network."""

    core_network_arn: Optional[str] = Field(default=UNSET, alias="CoreNetworkArn")
    """a core network ARN."""

    global_network_id: Optional[str] = Field(default=UNSET, alias="GlobalNetworkId")
    """The global network ID."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="OwnerAccountId")
    """The ID of the account owner."""

    state: Optional[StateCoreNetworkSummaryOrStr] = Field(default=UNSET, alias="State")
    """The state of a core network."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of a core network."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key-value tags associated with a core network summary."""


class CoreNetworkSummaryDict(TypedDict):
    core_network_id: NotRequired[str]
    core_network_arn: NotRequired[str]
    global_network_id: NotRequired[str]
    owner_account_id: NotRequired[str]
    state: NotRequired[StateCoreNetworkSummaryOrStr]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
