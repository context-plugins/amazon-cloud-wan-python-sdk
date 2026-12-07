from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_nat_rule import StateNatRuleOrStr


class NatRule(SdkBaseModel):
    rule_number: Optional[int] = Field(default=UNSET, alias="RuleNumber")
    """The rule number. Rule numbers identify the rules of an attachment and don't set the order in which rules are
    evaluated."""

    match_source_cidr: Optional[str] = Field(default=UNSET, alias="MatchSourceCidr")
    """The source CIDR block that the rule matches for traffic from the attachment."""

    nat_cidr: Optional[str] = Field(default=UNSET, alias="NatCidr")
    """The CIDR block that matching source addresses are translated to."""

    state: Optional[StateNatRuleOrStr] = Field(default=UNSET, alias="State")
    """The state of the NAT rule. The possible values are the following: CREATING: The rule is being created. MODIFYING:
    The rule is being modified. DELETING: The rule is being deleted. ACTIVATING: NAT gateway support is being enabled,
    and the rule is being applied. ACTIVATED: NAT gateway support is enabled, and the rule is applied. DEACTIVATING: NAT
    gateway support is being disabled, and the rule is being removed from use. DEACTIVATED: NAT gateway support is
    disabled, and the rule isn't applied. FAILED: The attachment failed to be created, and the rule isn't applied.
    PENDING_ATTACHMENT_ACCEPTANCE: T"""


class NatRuleDict(TypedDict):
    rule_number: NotRequired[int]
    match_source_cidr: NotRequired[str]
    nat_cidr: NotRequired[str]
    state: NotRequired[StateNatRuleOrStr]
