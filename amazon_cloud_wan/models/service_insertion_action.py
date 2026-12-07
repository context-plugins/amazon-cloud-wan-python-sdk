from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_service_insertion_action import ActionServiceInsertionActionOrStr
from .enums.mode import ModeOrStr
from .via import Via, ViaDict
from .when_sent_to import WhenSentTo, WhenSentToDict


class ServiceInsertionAction(SdkBaseModel):
    action: Optional[ActionServiceInsertionActionOrStr] = Field(default=UNSET, alias="Action")
    """The action the service insertion takes for traffic. send-via sends east-west traffic between attachments. send-to
    sends north-south traffic to the security appliance, and then from that to either the Internet or to an on-premesis
    location."""

    mode: Optional[ModeOrStr] = Field(default=UNSET, alias="Mode")
    """Describes the mode packets take for the send-via action. This is not used when the action is send-to. dual-hop
    packets traverse attachments in both the source to the destination core network edges. This mode requires that an
    inspection attachment must be present in all Regions of the service insertion-enabled segments. For single-hop,
    packets traverse a single intermediate inserted attachment. You can use EdgeOverride to specify a specific edge to
    use."""

    when_sent_to: Optional[WhenSentTo] = Field(default=UNSET, alias="WhenSentTo")
    via: Optional[Via] = Field(default=UNSET, alias="Via")


class ServiceInsertionActionDict(TypedDict):
    action: NotRequired[ActionServiceInsertionActionOrStr]
    mode: NotRequired[ModeOrStr]
    when_sent_to: NotRequired[WhenSentToDict]
    via: NotRequired[ViaDict]
