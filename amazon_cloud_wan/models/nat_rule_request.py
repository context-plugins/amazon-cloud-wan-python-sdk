from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NatRuleRequest(SdkBaseModel):
    rule_number: int = Field(alias="RuleNumber")
    """The rule number, from 1 to 32766. Each rule number must be unique for the attachment."""

    match_source_cidr: str = Field(alias="MatchSourceCidr")
    """The IPv4 CIDR block to match against the source address of traffic from the attachment. The CIDR block can't
    overlap with the multicast range (224.0.0.0/4)."""

    nat_cidr: str = Field(alias="NatCidr")
    """The IPv4 CIDR block to translate matching source addresses to. The prefix length must be the same as the prefix
    length of MatchSourceCidr. The CIDR block must be within a private (RFC 1918) or shared address space (RFC 6598)
    range. The CIDR blocks of the NAT rules of an attachment can't overlap with each other."""


class NatRuleRequestDict(TypedDict):
    rule_number: int
    match_source_cidr: str
    nat_cidr: str
