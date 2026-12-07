from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .core_network_change_event_values import CoreNetworkChangeEventValues, CoreNetworkChangeEventValuesDict
from .enums.action_core_network_change_event import ActionCoreNetworkChangeEventOrStr
from .enums.status_core_network_change_event import StatusCoreNetworkChangeEventOrStr
from .enums.type_core_network_change_event import TypeCoreNetworkChangeEventOrStr


class CoreNetworkChangeEvent(SdkBaseModel):
    type_: Optional[TypeCoreNetworkChangeEventOrStr] = Field(default=UNSET, alias="Type")
    """Describes the type of change event."""

    action: Optional[ActionCoreNetworkChangeEventOrStr] = Field(default=UNSET, alias="Action")
    """The action taken for the change event."""

    identifier_path: Optional[str] = Field(default=UNSET, alias="IdentifierPath")
    """Uniquely identifies the path for a change within the changeset. For example, the IdentifierPath for a core
    network segment change might be "CORE_NETWORK_SEGMENT/us-east-1/devsegment"."""

    event_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EventTime")
    """The timestamp for an event change in status."""

    status: Optional[StatusCoreNetworkChangeEventOrStr] = Field(default=UNSET, alias="Status")
    """The status of the core network change event."""

    values: Optional[CoreNetworkChangeEventValues] = Field(default=UNSET, alias="Values")


class CoreNetworkChangeEventDict(TypedDict):
    type_: NotRequired[TypeCoreNetworkChangeEventOrStr]
    action: NotRequired[ActionCoreNetworkChangeEventOrStr]
    identifier_path: NotRequired[str]
    event_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusCoreNetworkChangeEventOrStr]
    values: NotRequired[CoreNetworkChangeEventValuesDict]
