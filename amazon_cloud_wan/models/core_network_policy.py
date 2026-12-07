from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .core_network_policy_error import CoreNetworkPolicyError, CoreNetworkPolicyErrorDict
from .enums.alias import AliasOrStr
from .enums.change_set_state import ChangeSetStateOrStr


class CoreNetworkPolicy(SdkBaseModel):
    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of a core network."""

    policy_version_id: Optional[int] = Field(default=UNSET, alias="PolicyVersionId")
    """The ID of the policy version."""

    alias: Optional[AliasOrStr] = Field(default=UNSET, alias="Alias")
    """Whether a core network policy is the current LIVE policy or the most recently submitted policy."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of a core network policy."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when a core network policy was created."""

    change_set_state: Optional[ChangeSetStateOrStr] = Field(default=UNSET, alias="ChangeSetState")
    """The state of a core network policy."""

    policy_errors: Optional[list[CoreNetworkPolicyError]] = Field(default=UNSET, alias="PolicyErrors")
    """Describes any errors in a core network policy."""

    policy_document: Optional[str] = Field(default=UNSET, alias="PolicyDocument")
    """Describes a core network policy."""


class CoreNetworkPolicyDict(TypedDict):
    core_network_id: NotRequired[str]
    policy_version_id: NotRequired[int]
    alias: NotRequired[AliasOrStr]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    change_set_state: NotRequired[ChangeSetStateOrStr]
    policy_errors: NotRequired[list[CoreNetworkPolicyErrorDict]]
    policy_document: NotRequired[str]
