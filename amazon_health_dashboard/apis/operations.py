from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.describe_service_lifecycle_error import (
    DescribeServiceLifecycleErrorBody,
    describe_service_lifecycle_error_mapper,
)
from ..models.enums.x_amz_target_aws_health_ap_is_and_notifications_operations_api import (
    XAmzTargetAwsHealthApIsAndNotificationsOperationsApiOrStr,
)
from ..models.enums.x_amz_target_describe_service_lifecycle import XAmzTargetDescribeServiceLifecycleOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def describe_entity_aggregates_for_organization(
        self,
        x_amz_target: XAmzTargetAwsHealthApIsAndNotificationsOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of entity aggregates for your Organizations that are affected by each of the specified events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_entity_aggregates_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_service_lifecycle(
        self,
        x_amz_target: XAmzTargetDescribeServiceLifecycleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns lifecycle information for Amazon Web Services services, including end-of-life dates, version
        recommendations, and lifecycle events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_service_lifecycle(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def describe_entity_aggregates_for_organization(
        self,
        x_amz_target: XAmzTargetAwsHealthApIsAndNotificationsOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of entity aggregates for your Organizations that are affected by each of the specified events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_entity_aggregates_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_service_lifecycle(
        self,
        x_amz_target: XAmzTargetDescribeServiceLifecycleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns lifecycle information for Amazon Web Services services, including end-of-life dates, version
        recommendations, and lifecycle events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_service_lifecycle(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_entity_aggregates_for_organization(
        self,
        x_amz_target: XAmzTargetAwsHealthApIsAndNotificationsOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a list of entity aggregates for your Organizations that are affected by each of the specified events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEntityAggregatesForOrganization"),
            headers=[
                param[XAmzTargetAwsHealthApIsAndNotificationsOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_service_lifecycle(
        self,
        x_amz_target: XAmzTargetDescribeServiceLifecycleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeServiceLifecycleErrorBody]:
        """Returns lifecycle information for Amazon Web Services services, including end-of-life dates, version
        recommendations, and lifecycle events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeServiceLifecycle"),
            headers=[
                param[XAmzTargetDescribeServiceLifecycleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_service_lifecycle_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_entity_aggregates_for_organization(
        self,
        x_amz_target: XAmzTargetAwsHealthApIsAndNotificationsOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a list of entity aggregates for your Organizations that are affected by each of the specified events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEntityAggregatesForOrganization"),
            headers=[
                param[XAmzTargetAwsHealthApIsAndNotificationsOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_service_lifecycle(
        self,
        x_amz_target: XAmzTargetDescribeServiceLifecycleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeServiceLifecycleErrorBody]:
        """Returns lifecycle information for Amazon Web Services services, including end-of-life dates, version
        recommendations, and lifecycle events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeServiceLifecycle"),
            headers=[
                param[XAmzTargetDescribeServiceLifecycleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_service_lifecycle_error_mapper,
            request_options=request_options,
        )
