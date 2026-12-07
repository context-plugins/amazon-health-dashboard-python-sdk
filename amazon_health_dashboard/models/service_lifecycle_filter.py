from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceLifecycleFilter(SdkBaseModel):
    service: Optional[str] = UNSET
    """The Amazon Web Services service name to filter by."""


class ServiceLifecycleFilterDict(TypedDict):
    service: NotRequired[str]
