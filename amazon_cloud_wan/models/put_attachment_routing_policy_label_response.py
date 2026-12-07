from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutAttachmentRoutingPolicyLabelResponse(SdkBaseModel):
    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of the core network containing the attachment."""

    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The ID of the attachment that received the routing policy label."""

    routing_policy_label: Optional[str] = Field(default=UNSET, alias="RoutingPolicyLabel")
    """The routing policy label that was applied to the attachment."""


class PutAttachmentRoutingPolicyLabelResponseDict(TypedDict):
    core_network_id: NotRequired[str]
    attachment_id: NotRequired[str]
    routing_policy_label: NotRequired[str]
