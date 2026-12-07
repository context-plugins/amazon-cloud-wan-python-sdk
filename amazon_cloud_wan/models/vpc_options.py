from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcOptions(SdkBaseModel):
    ipv6_support: Optional[bool] = Field(default=UNSET, alias="Ipv6Support")
    """Indicates whether IPv6 is supported."""

    appliance_mode_support: Optional[bool] = Field(default=UNSET, alias="ApplianceModeSupport")
    """Indicates whether appliance mode is supported. If enabled, traffic flow between a source and destination use the
    same Availability Zone for the VPC attachment for the lifetime of that flow. The default value is false."""

    dns_support: Optional[bool] = Field(default=UNSET, alias="DnsSupport")
    """Indicates whether DNS is supported."""

    security_group_referencing_support: Optional[bool] = Field(default=UNSET, alias="SecurityGroupReferencingSupport")
    """Indicates whether security group referencing is enabled for this VPC attachment. The default is true. However, at
    the core network policy-level the default is set to false."""


class VpcOptionsDict(TypedDict):
    ipv6_support: NotRequired[bool]
    appliance_mode_support: NotRequired[bool]
    dns_support: NotRequired[bool]
    security_group_referencing_support: NotRequired[bool]
