from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionServiceInsertionAction(str, Enum):
    """The action the service insertion takes for traffic. send-via sends east-west traffic between attachments. send-to
    sends north-south traffic to the security appliance, and then from that to either the Internet or to an on-premesis
    location."""

    SEND_VIA = "send-via"
    SEND_TO = "send-to"

    __str__ = str.__str__


ActionServiceInsertionActionOrStr: TypeAlias = Annotated[
    ActionServiceInsertionAction | str, open_enum_validator(ActionServiceInsertionAction)
]
