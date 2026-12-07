from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidPaginationTokenError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidPaginationTokenErrorDict(TypedDict):
    message: NotRequired[str]
