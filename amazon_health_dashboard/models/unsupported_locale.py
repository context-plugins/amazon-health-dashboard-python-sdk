from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnsupportedLocale(SdkBaseModel):
    message: Optional[str] = UNSET


class UnsupportedLocaleDict(TypedDict):
    message: NotRequired[str]
