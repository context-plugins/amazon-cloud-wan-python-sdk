from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NatConfigurationsRequest(SdkBaseModel):
    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of a core network. Returns the NAT configurations of attachments in the core network that support NAT."""

    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The ID of an attachment. Returns the NAT configuration of the specified attachment. If you specify both an
    attachment ID and a core network ID, the attachment ID is used."""

    filters: Optional[dict[str, Any]] = Field(default=UNSET, alias="Filters")
    """The filters to apply to the results. Values for the same filter are joined with OR, and different filters are
    joined with AND. You can specify up to 10 filter values in total. The following filters are supported:
    nat-gateway-support: The state of NAT gateway support on the attachment, for example ENABLED.
    nat-system-route-support: Whether system routes are installed for the attachment, true or false. rule-number: The
    rule number of a NAT rule. match-source-cidr: The source CIDR block of a NAT rule. The value must exactly match the
    CIDR block of the rule. nat-cidr: The NAT CIDR block of a NAT r"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class NatConfigurationsRequestDict(TypedDict):
    core_network_id: NotRequired[str]
    attachment_id: NotRequired[str]
    filters: NotRequired[dict[str, Any]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
