from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AliasGetCoreNetworkPolicy(str, Enum):
    LIVE = "LIVE"
    LATEST = "LATEST"

    __str__ = str.__str__


AliasGetCoreNetworkPolicyOrStr: TypeAlias = Annotated[
    AliasGetCoreNetworkPolicy | str, open_enum_validator(AliasGetCoreNetworkPolicy)
]
