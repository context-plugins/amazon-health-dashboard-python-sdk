from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCodeVariantJdpaso(str, Enum):
    IMPAIRED = "IMPAIRED"
    UNIMPAIRED = "UNIMPAIRED"
    UNKNOWN = "UNKNOWN"
    PENDING = "PENDING"
    RESOLVED = "RESOLVED"

    __str__ = str.__str__


StatusCodeVariantJdpasoOrStr: TypeAlias = Annotated[
    StatusCodeVariantJdpaso | str, open_enum_validator(StatusCodeVariantJdpaso)
]
