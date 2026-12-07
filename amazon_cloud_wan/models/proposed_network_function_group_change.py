from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ProposedNetworkFunctionGroupChange(SdkBaseModel):
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The list of proposed changes to the key-value tags associated with the network function group."""

    attachment_policy_rule_number: Optional[int] = Field(default=UNSET, alias="AttachmentPolicyRuleNumber")
    """The proposed new attachment policy rule number for the network function group."""

    network_function_group_name: Optional[str] = Field(default=UNSET, alias="NetworkFunctionGroupName")
    """The proposed name change for the network function group name."""


class ProposedNetworkFunctionGroupChangeDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]
    attachment_policy_rule_number: NotRequired[int]
    network_function_group_name: NotRequired[str]
