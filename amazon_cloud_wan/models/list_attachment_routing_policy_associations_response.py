from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment_routing_policy_association_summary import (
    AttachmentRoutingPolicyAssociationSummary,
    AttachmentRoutingPolicyAssociationSummaryDict,
)


class ListAttachmentRoutingPolicyAssociationsResponse(SdkBaseModel):
    attachment_routing_policy_associations: Optional[list[AttachmentRoutingPolicyAssociationSummary]] = Field(
        default=UNSET, alias="AttachmentRoutingPolicyAssociations"
    )
    """The list of attachment routing policy associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ListAttachmentRoutingPolicyAssociationsResponseDict(TypedDict):
    attachment_routing_policy_associations: NotRequired[list[AttachmentRoutingPolicyAssociationSummaryDict]]
    next_token: NotRequired[str]
