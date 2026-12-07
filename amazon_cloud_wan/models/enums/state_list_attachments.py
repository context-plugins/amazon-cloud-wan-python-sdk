from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateListAttachments(str, Enum):
    REJECTED = "REJECTED"
    PENDING_ATTACHMENT_ACCEPTANCE = "PENDING_ATTACHMENT_ACCEPTANCE"
    CREATING = "CREATING"
    FAILED = "FAILED"
    AVAILABLE = "AVAILABLE"
    UPDATING = "UPDATING"
    PENDING_NETWORK_UPDATE = "PENDING_NETWORK_UPDATE"
    PENDING_TAG_ACCEPTANCE = "PENDING_TAG_ACCEPTANCE"
    DELETING = "DELETING"

    __str__ = str.__str__


StateListAttachmentsOrStr: TypeAlias = Annotated[StateListAttachments | str, open_enum_validator(StateListAttachments)]
