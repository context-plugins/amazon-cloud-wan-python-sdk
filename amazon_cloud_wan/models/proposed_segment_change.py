from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ProposedSegmentChange(SdkBaseModel):
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The list of key-value tags that changed for the segment."""

    attachment_policy_rule_number: Optional[int] = Field(default=UNSET, alias="AttachmentPolicyRuleNumber")
    """The rule number in the policy document that applies to this change."""

    segment_name: Optional[str] = Field(default=UNSET, alias="SegmentName")
    """The name of the segment to change."""


class ProposedSegmentChangeDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]
    attachment_policy_rule_number: NotRequired[int]
    segment_name: NotRequired[str]
