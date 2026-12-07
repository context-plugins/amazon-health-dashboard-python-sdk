from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_lifecycle import ServiceLifecycle, ServiceLifecycleDict


class DescribeServiceLifecycleResponse(SdkBaseModel):
    service_lifecycles: Optional[list[ServiceLifecycle]] = Field(default=UNSET, alias="serviceLifecycles")
    """The list of service lifecycle entries matching the filter criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the results of a search are large, only a portion of the results are returned, and a nextToken pagination
    token is returned in the response. To retrieve the next batch of results, reissue the search request and include the
    returned token. When all results have been returned, the response does not contain a pagination token value."""


class DescribeServiceLifecycleResponseDict(TypedDict):
    service_lifecycles: NotRequired[list[ServiceLifecycleDict]]
    next_token: NotRequired[str]
