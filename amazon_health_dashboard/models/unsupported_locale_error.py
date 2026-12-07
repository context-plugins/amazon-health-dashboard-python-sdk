from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnsupportedLocaleError(SdkBaseModel):
    message: Optional[str] = UNSET


class UnsupportedLocaleErrorDict(TypedDict):
    message: NotRequired[str]
