from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAwsNetworkManagerSitesApi(str, Enum):
    """The state of the site."""

    PENDING = "PENDING"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


StateAwsNetworkManagerSitesApiOrStr: TypeAlias = Annotated[
    StateAwsNetworkManagerSitesApi | str, open_enum_validator(StateAwsNetworkManagerSitesApi)
]
