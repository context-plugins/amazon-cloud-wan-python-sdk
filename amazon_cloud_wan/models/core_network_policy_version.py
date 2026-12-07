from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.alias_core_network_policy_version import AliasCoreNetworkPolicyVersionOrStr
from .enums.change_set_state_core_network_policy_version import ChangeSetStateCoreNetworkPolicyVersionOrStr


class CoreNetworkPolicyVersion(SdkBaseModel):
    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of a core network."""

    policy_version_id: Optional[int] = Field(default=UNSET, alias="PolicyVersionId")
    """The ID of the policy version."""

    alias: Optional[AliasCoreNetworkPolicyVersionOrStr] = Field(default=UNSET, alias="Alias")
    """Whether a core network policy is the current policy or the most recently submitted policy."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of a core network policy version."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when a core network policy version was created."""

    change_set_state: Optional[ChangeSetStateCoreNetworkPolicyVersionOrStr] = Field(
        default=UNSET, alias="ChangeSetState"
    )
    """The status of the policy version change set."""


class CoreNetworkPolicyVersionDict(TypedDict):
    core_network_id: NotRequired[str]
    policy_version_id: NotRequired[int]
    alias: NotRequired[AliasCoreNetworkPolicyVersionOrStr]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    change_set_state: NotRequired[ChangeSetStateCoreNetworkPolicyVersionOrStr]
