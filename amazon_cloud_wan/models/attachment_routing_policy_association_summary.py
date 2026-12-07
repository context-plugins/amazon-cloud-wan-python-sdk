from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttachmentRoutingPolicyAssociationSummary(SdkBaseModel):
    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The ID of the attachment associated with the routing policy."""

    pending_routing_policies: Optional[list[str]] = Field(default=UNSET, alias="PendingRoutingPolicies")
    """The list of routing policies that are pending association with the attachment."""

    associated_routing_policies: Optional[list[str]] = Field(default=UNSET, alias="AssociatedRoutingPolicies")
    """The list of routing policies currently associated with the attachment."""

    routing_policy_label: Optional[str] = Field(default=UNSET, alias="RoutingPolicyLabel")
    """The routing policy label associated with the attachment."""


class AttachmentRoutingPolicyAssociationSummaryDict(TypedDict):
    attachment_id: NotRequired[str]
    pending_routing_policies: NotRequired[list[str]]
    associated_routing_policies: NotRequired[list[str]]
    routing_policy_label: NotRequired[str]
