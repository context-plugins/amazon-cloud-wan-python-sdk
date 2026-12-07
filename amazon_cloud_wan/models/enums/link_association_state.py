from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LinkAssociationState(str, Enum):
    """The state of the association."""

    PENDING = "PENDING"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    DELETED = "DELETED"

    __str__ = str.__str__


LinkAssociationStateOrStr: TypeAlias = Annotated[LinkAssociationState | str, open_enum_validator(LinkAssociationState)]
