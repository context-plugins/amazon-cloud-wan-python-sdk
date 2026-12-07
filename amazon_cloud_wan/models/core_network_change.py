from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .core_network_change_values import CoreNetworkChangeValues, CoreNetworkChangeValuesDict
from .enums.action import ActionOrStr
from .enums.type_core_network_change import TypeCoreNetworkChangeOrStr


class CoreNetworkChange(SdkBaseModel):
    type_: Optional[TypeCoreNetworkChangeOrStr] = Field(default=UNSET, alias="Type")
    """The type of change."""

    action: Optional[ActionOrStr] = Field(default=UNSET, alias="Action")
    """The action to take for a core network."""

    identifier: Optional[str] = Field(default=UNSET, alias="Identifier")
    """The resource identifier."""

    previous_values: Optional[CoreNetworkChangeValues] = Field(default=UNSET, alias="PreviousValues")
    new_values: Optional[CoreNetworkChangeValues] = Field(default=UNSET, alias="NewValues")
    identifier_path: Optional[str] = Field(default=UNSET, alias="IdentifierPath")
    """Uniquely identifies the path for a change within the changeset. For example, the IdentifierPath for a core
    network segment change might be "CORE_NETWORK_SEGMENT/us-east-1/devsegment"."""


class CoreNetworkChangeDict(TypedDict):
    type_: NotRequired[TypeCoreNetworkChangeOrStr]
    action: NotRequired[ActionOrStr]
    identifier: NotRequired[str]
    previous_values: NotRequired[CoreNetworkChangeValuesDict]
    new_values: NotRequired[CoreNetworkChangeValuesDict]
    identifier_path: NotRequired[str]
