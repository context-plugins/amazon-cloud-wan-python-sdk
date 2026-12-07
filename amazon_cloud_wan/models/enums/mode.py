from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Mode(str, Enum):
    """Describes the mode packets take for the send-via action. This is not used when the action is send-to. dual-hop
    packets traverse attachments in both the source to the destination core network edges. This mode requires that an
    inspection attachment must be present in all Regions of the service insertion-enabled segments. For single-hop,
    packets traverse a single intermediate inserted attachment. You can use EdgeOverride to specify a specific edge to
    use."""

    DUAL_HOP = "dual-hop"
    SINGLE_HOP = "single-hop"

    __str__ = str.__str__


ModeOrStr: TypeAlias = Annotated[Mode | str, open_enum_validator(Mode)]
