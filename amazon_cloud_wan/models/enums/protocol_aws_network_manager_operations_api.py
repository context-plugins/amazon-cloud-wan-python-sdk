from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolAwsNetworkManagerOperationsApi(str, Enum):
    """The protocol used for the attachment connection."""

    GRE = "GRE"
    NO_ENCAP = "NO_ENCAP"

    __str__ = str.__str__


ProtocolAwsNetworkManagerOperationsApiOrStr: TypeAlias = Annotated[
    ProtocolAwsNetworkManagerOperationsApi | str, open_enum_validator(ProtocolAwsNetworkManagerOperationsApi)
]
