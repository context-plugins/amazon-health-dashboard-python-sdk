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
from ..errors.describe_affected_accounts_for_organization_error import (
    DescribeAffectedAccountsForOrganizationErrorBody,
    describe_affected_accounts_for_organization_error_mapper,
)
from ..errors.describe_affected_entities_error import (
    DescribeAffectedEntitiesErrorBody,
    describe_affected_entities_error_mapper,
)
from ..errors.describe_affected_entities_for_organization_error import (
    DescribeAffectedEntitiesForOrganizationErrorBody,
    describe_affected_entities_for_organization_error_mapper,
)
from ..errors.describe_event_aggregates_error import (
    DescribeEventAggregatesErrorBody,
    describe_event_aggregates_error_mapper,
)
from ..errors.describe_event_details_error import DescribeEventDetailsErrorBody, describe_event_details_error_mapper
from ..errors.describe_event_details_for_organization_error import (
    DescribeEventDetailsForOrganizationErrorBody,
    describe_event_details_for_organization_error_mapper,
)
from ..errors.describe_event_types_error import DescribeEventTypesErrorBody, describe_event_types_error_mapper
from ..errors.describe_events_error import DescribeEventsErrorBody, describe_events_error_mapper
from ..errors.describe_events_for_organization_error import (
    DescribeEventsForOrganizationErrorBody,
    describe_events_for_organization_error_mapper,
)
from ..errors.disable_health_service_access_for_organization_error import (
    DisableHealthServiceAccessForOrganizationErrorBody,
    disable_health_service_access_for_organization_error_mapper,
)
from ..errors.enable_health_service_access_for_organization_error import (
    EnableHealthServiceAccessForOrganizationErrorBody,
    enable_health_service_access_for_organization_error_mapper,
)
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_describe_affected_entities import XAmzTargetDescribeAffectedEntitiesOrStr
from ..models.enums.x_amz_target_describe_affected_entities_for_organization import (
    XAmzTargetDescribeAffectedEntitiesForOrganizationOrStr,
)
from ..models.enums.x_amz_target_describe_entity_aggregates import XAmzTargetDescribeEntityAggregatesOrStr
from ..models.enums.x_amz_target_describe_event_aggregates import XAmzTargetDescribeEventAggregatesOrStr
from ..models.enums.x_amz_target_describe_event_details import XAmzTargetDescribeEventDetailsOrStr
from ..models.enums.x_amz_target_describe_event_details_for_organization import (
    XAmzTargetDescribeEventDetailsForOrganizationOrStr,
)
from ..models.enums.x_amz_target_describe_event_types import XAmzTargetDescribeEventTypesOrStr
from ..models.enums.x_amz_target_describe_events import XAmzTargetDescribeEventsOrStr
from ..models.enums.x_amz_target_describe_events_for_organization import XAmzTargetDescribeEventsForOrganizationOrStr
from ..models.enums.x_amz_target_describe_health_service_status_for_organization import (
    XAmzTargetDescribeHealthServiceStatusForOrganizationOrStr,
)
from ..models.enums.x_amz_target_disable_health_service_access_for_organization import (
    XAmzTargetDisableHealthServiceAccessForOrganizationOrStr,
)
from ..models.enums.x_amz_target_enable_health_service_access_for_organization import (
    XAmzTargetEnableHealthServiceAccessForOrganizationOrStr,
)
from ..server.server import Server


class AwsHealthApisAndNotifications:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AwsHealthApisAndNotificationsWithRawResponse(client, server, auth)

    def describe_affected_accounts_for_organization(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of accounts in the organization from Organizations that are affected by the provided event.
        For more information about the different types of Health events, see Event. Before you can call this operation,
        you must first enable Health to work with Organizations. To do this, call the
        EnableHealthServiceAccessForOrganization operation from your organization's management account. This API
        operation uses pagination. Specify the nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_affected_accounts_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_affected_entities(
        self,
        x_amz_target: XAmzTargetDescribeAffectedEntitiesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of entities that have been affected by the specified events, based on the specified filter
        criteria. Entities can refer to individual customer resources, groups of customer resources, or any other
        construct, depending on the Amazon Web Services service. Events that have impact beyond that of the affected
        entities, or where the extent of impact is unknown, include at least one entity indicating this. At least one
        event ARN is required. This API operation uses pagination. Specify the nextToken parameter in the next request
        to return more results. This operation supports resource-level permissions. You can use this operation to allow
        or deny access to specific Health events. For more information, see Resource- and action-based conditions in the
        Health User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken; UnsupportedLocale ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_affected_entities(x_amz_target, request_options=request_options))

    def describe_affected_entities_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeAffectedEntitiesForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of entities that have been affected by one or more events for one or more accounts in your
        organization in Organizations, based on the filter criteria. Entities can refer to individual customer
        resources, groups of customer resources, or any other construct, depending on the Amazon Web Services service.
        At least one event Amazon Resource Name (ARN) and account ID are required. Before you can call this operation,
        you must first enable Health to work with Organizations. To do this, call the
        EnableHealthServiceAccessForOrganization operation from your organization's management account. This API
        operation uses pagination. Specify the nextToken parameter in the next request to return more results. This
        operation doesn't support resource-level permissions. You can't use this operation to allow or deny access to
        specific Health events. For more information, see Resource- and action-based conditions in the Health User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken; UnsupportedLocale ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_affected_entities_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_entity_aggregates(
        self,
        x_amz_target: XAmzTargetDescribeEntityAggregatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the number of entities that are affected by each of the specified events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_entity_aggregates(x_amz_target, request_options=request_options))

    def describe_event_aggregates(
        self,
        x_amz_target: XAmzTargetDescribeEventAggregatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the number of events of each event type (issue, scheduled change, and account notification). If no
        filter is specified, the counts of all events in each category are returned. This API operation uses pagination.
        Specify the nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_event_aggregates(x_amz_target, request_options=request_options))

    def describe_event_details(
        self, x_amz_target: XAmzTargetDescribeEventDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns detailed information about one or more specified events. Information includes standard event data
        (Amazon Web Services Region, service, and so on, as returned by DescribeEvents), a detailed event description,
        and possible additional metadata that depends upon the nature of the event. Affected entities are not included.
        To retrieve the entities, use the DescribeAffectedEntities operation. If a specified event can't be retrieved,
        an error message is returned for that event. This operation supports resource-level permissions. You can use
        this operation to allow or deny access to specific Health events. For more information, see Resource- and
        action-based conditions in the Health User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UnsupportedLocale ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_event_details(x_amz_target, request_options=request_options))

    def describe_event_details_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeEventDetailsForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information about one or more specified events for one or more Amazon Web Services accounts
        in your organization. This information includes standard event data (such as the Amazon Web Services Region and
        service), an event description, and (depending on the event) possible metadata. This operation doesn't return
        affected entities, such as the resources related to the event. To return affected entities, use the
        DescribeAffectedEntitiesForOrganization operation. Before you can call this operation, you must first enable
        Health to work with Organizations. To do this, call the EnableHealthServiceAccessForOrganization operation from
        your organization's management account. When you call the DescribeEventDetailsForOrganization operation, specify
        the organizationEventDetailFilters object in the request. Depending on the Health event type, note the following
        differences: To return event details for a public event, you must specify a null value for the awsAccountId
        parameter. If you specify an account ID for a public event, Health returns an error message because public
        events aren't specific to an account. To return event details for an event that is specific to an account i

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UnsupportedLocale ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_event_details_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_event_types(
        self, x_amz_target: XAmzTargetDescribeEventTypesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the event types that meet the specified filter criteria. You can use this API operation to find
        information about the Health event, such as the category, Amazon Web Services service, and event code. The
        metadata for each event appears in the EventType object. If you don't specify a filter criteria, the API
        operation returns all event types, in no particular order. This API operation uses pagination. Specify the
        nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken; UnsupportedLocale ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_event_types(x_amz_target, request_options=request_options))

    def describe_events(
        self, x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about events that meet the specified filter criteria. Events are returned in a summary
        form and do not include the detailed description, any additional metadata that depends on the event type, or any
        affected resources. To retrieve that information, use the DescribeEventDetails and DescribeAffectedEntities
        operations. If no filter criteria are specified, all events are returned. Results are sorted by
        lastModifiedTime, starting with the most recent event. When you call the DescribeEvents operation and specify an
        entity for the entityValues parameter, Health might return public events that aren't specific to that resource.
        For example, if you call DescribeEvents and specify an ID for an Amazon Elastic Compute Cloud (Amazon EC2)
        instance, Health might return events that aren't specific to that resource or service. To get events that are
        specific to a service, use the services parameter in the filter object. For more information, see Event. This
        API operation uses pagination. Specify the nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken; UnsupportedLocale ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_events(x_amz_target, request_options=request_options))

    def describe_events_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeEventsForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about events across your organization in Organizations. You can use thefilters parameter
        to specify the events that you want to return. Events are returned in a summary form and don't include the
        affected accounts, detailed description, any additional metadata that depends on the event type, or any affected
        resources. To retrieve that information, use the following operations: DescribeAffectedAccountsForOrganization
        DescribeEventDetailsForOrganization DescribeAffectedEntitiesForOrganization If you don't specify a filter, the
        DescribeEventsForOrganizations returns all events across your organization. Results are sorted by
        lastModifiedTime, starting with the most recent event. For more information about the different types of Health
        events, see Event. Before you can call this operation, you must first enable Health to work with Organizations.
        To do this, call the EnableHealthServiceAccessForOrganization operation from your organization's management
        account. This API operation uses pagination. Specify the nextToken parameter in the next request to return more
        results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken; UnsupportedLocale ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_events_for_organization(x_amz_target, request_options=request_options)
        )

    def describe_health_service_status_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeHealthServiceStatusForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This operation provides status information on enabling or disabling Health to work with your organization. To
        call this operation, you must use the organization's management account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_health_service_status_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    def disable_health_service_access_for_organization(
        self,
        x_amz_target: XAmzTargetDisableHealthServiceAccessForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables Health from working with Organizations. To call this operation, you must sign in to the
        organization's management account. For more information, see Aggregating Health events in the Health User Guide.
        This operation doesn't remove the service-linked role from the management account in your organization. You must
        use the IAM console, API, or Command Line Interface (CLI) to remove the service-linked role. For more
        information, see Deleting a Service-Linked Role in the IAM User Guide. You can also disable the organizational
        feature by using the Organizations DisableAWSServiceAccess API operation. After you call this operation, Health
        stops aggregating events for all other Amazon Web Services accounts in your organization. If you call the Health
        API operations for organizational view, Health returns an error. Health continues to aggregate health events for
        your Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disable_health_service_access_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    def enable_health_service_access_for_organization(
        self,
        x_amz_target: XAmzTargetEnableHealthServiceAccessForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables Health to work with Organizations. You can use the organizational view feature to aggregate events
        from all Amazon Web Services accounts in your organization in a centralized location. This operation also
        creates a service-linked role for the management account in the organization. To call this operation, you must
        meet the following requirements: You must have a Business, Enterprise On-Ramp, or Enterprise Support plan from
        Amazon Web Services Support to use the Health API. If you call the Health API from an Amazon Web Services
        account that doesn't have a Business, Enterprise On-Ramp, or Enterprise Support plan, you receive a
        SubscriptionRequiredException error. You must have permission to call this operation from the organization's
        management account. For example IAM policies, see Health identity-based policy examples. If you don't have the
        required support plan, you can instead use the Health console to enable the organizational view feature. For
        more information, see Aggregating Health events in the Health User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.enable_health_service_access_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AwsHealthApisAndNotificationsWithRawResponse:
        return self._with_raw_response


class AsyncAwsHealthApisAndNotifications:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAwsHealthApisAndNotificationsWithRawResponse(client, server, auth)

    async def describe_affected_accounts_for_organization(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of accounts in the organization from Organizations that are affected by the provided event.
        For more information about the different types of Health events, see Event. Before you can call this operation,
        you must first enable Health to work with Organizations. To do this, call the
        EnableHealthServiceAccessForOrganization operation from your organization's management account. This API
        operation uses pagination. Specify the nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_affected_accounts_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_affected_entities(
        self,
        x_amz_target: XAmzTargetDescribeAffectedEntitiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of entities that have been affected by the specified events, based on the specified filter
        criteria. Entities can refer to individual customer resources, groups of customer resources, or any other
        construct, depending on the Amazon Web Services service. Events that have impact beyond that of the affected
        entities, or where the extent of impact is unknown, include at least one entity indicating this. At least one
        event ARN is required. This API operation uses pagination. Specify the nextToken parameter in the next request
        to return more results. This operation supports resource-level permissions. You can use this operation to allow
        or deny access to specific Health events. For more information, see Resource- and action-based conditions in the
        Health User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken; UnsupportedLocale ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_affected_entities(x_amz_target, request_options=request_options)
        )

    async def describe_affected_entities_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeAffectedEntitiesForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of entities that have been affected by one or more events for one or more accounts in your
        organization in Organizations, based on the filter criteria. Entities can refer to individual customer
        resources, groups of customer resources, or any other construct, depending on the Amazon Web Services service.
        At least one event Amazon Resource Name (ARN) and account ID are required. Before you can call this operation,
        you must first enable Health to work with Organizations. To do this, call the
        EnableHealthServiceAccessForOrganization operation from your organization's management account. This API
        operation uses pagination. Specify the nextToken parameter in the next request to return more results. This
        operation doesn't support resource-level permissions. You can't use this operation to allow or deny access to
        specific Health events. For more information, see Resource- and action-based conditions in the Health User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken; UnsupportedLocale ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_affected_entities_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_entity_aggregates(
        self,
        x_amz_target: XAmzTargetDescribeEntityAggregatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the number of entities that are affected by each of the specified events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_entity_aggregates(x_amz_target, request_options=request_options)
        )

    async def describe_event_aggregates(
        self,
        x_amz_target: XAmzTargetDescribeEventAggregatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the number of events of each event type (issue, scheduled change, and account notification). If no
        filter is specified, the counts of all events in each category are returned. This API operation uses pagination.
        Specify the nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_event_aggregates(x_amz_target, request_options=request_options)
        )

    async def describe_event_details(
        self,
        x_amz_target: XAmzTargetDescribeEventDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information about one or more specified events. Information includes standard event data
        (Amazon Web Services Region, service, and so on, as returned by DescribeEvents), a detailed event description,
        and possible additional metadata that depends upon the nature of the event. Affected entities are not included.
        To retrieve the entities, use the DescribeAffectedEntities operation. If a specified event can't be retrieved,
        an error message is returned for that event. This operation supports resource-level permissions. You can use
        this operation to allow or deny access to specific Health events. For more information, see Resource- and
        action-based conditions in the Health User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UnsupportedLocale ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_event_details(x_amz_target, request_options=request_options)
        )

    async def describe_event_details_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeEventDetailsForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information about one or more specified events for one or more Amazon Web Services accounts
        in your organization. This information includes standard event data (such as the Amazon Web Services Region and
        service), an event description, and (depending on the event) possible metadata. This operation doesn't return
        affected entities, such as the resources related to the event. To return affected entities, use the
        DescribeAffectedEntitiesForOrganization operation. Before you can call this operation, you must first enable
        Health to work with Organizations. To do this, call the EnableHealthServiceAccessForOrganization operation from
        your organization's management account. When you call the DescribeEventDetailsForOrganization operation, specify
        the organizationEventDetailFilters object in the request. Depending on the Health event type, note the following
        differences: To return event details for a public event, you must specify a null value for the awsAccountId
        parameter. If you specify an account ID for a public event, Health returns an error message because public
        events aren't specific to an account. To return event details for an event that is specific to an account i

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UnsupportedLocale ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_event_details_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_event_types(
        self,
        x_amz_target: XAmzTargetDescribeEventTypesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the event types that meet the specified filter criteria. You can use this API operation to find
        information about the Health event, such as the category, Amazon Web Services service, and event code. The
        metadata for each event appears in the EventType object. If you don't specify a filter criteria, the API
        operation returns all event types, in no particular order. This API operation uses pagination. Specify the
        nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken; UnsupportedLocale ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_event_types(x_amz_target, request_options=request_options))

    async def describe_events(
        self, x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about events that meet the specified filter criteria. Events are returned in a summary
        form and do not include the detailed description, any additional metadata that depends on the event type, or any
        affected resources. To retrieve that information, use the DescribeEventDetails and DescribeAffectedEntities
        operations. If no filter criteria are specified, all events are returned. Results are sorted by
        lastModifiedTime, starting with the most recent event. When you call the DescribeEvents operation and specify an
        entity for the entityValues parameter, Health might return public events that aren't specific to that resource.
        For example, if you call DescribeEvents and specify an ID for an Amazon Elastic Compute Cloud (Amazon EC2)
        instance, Health might return events that aren't specific to that resource or service. To get events that are
        specific to a service, use the services parameter in the filter object. For more information, see Event. This
        API operation uses pagination. Specify the nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken; UnsupportedLocale ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_events(x_amz_target, request_options=request_options))

    async def describe_events_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeEventsForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about events across your organization in Organizations. You can use thefilters parameter
        to specify the events that you want to return. Events are returned in a summary form and don't include the
        affected accounts, detailed description, any additional metadata that depends on the event type, or any affected
        resources. To retrieve that information, use the following operations: DescribeAffectedAccountsForOrganization
        DescribeEventDetailsForOrganization DescribeAffectedEntitiesForOrganization If you don't specify a filter, the
        DescribeEventsForOrganizations returns all events across your organization. Results are sorted by
        lastModifiedTime, starting with the most recent event. For more information about the different types of Health
        events, see Event. Before you can call this operation, you must first enable Health to work with Organizations.
        To do this, call the EnableHealthServiceAccessForOrganization operation from your organization's management
        account. This API operation uses pagination. Specify the nextToken parameter in the next request to return more
        results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPaginationToken; UnsupportedLocale ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_events_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_health_service_status_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeHealthServiceStatusForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This operation provides status information on enabling or disabling Health to work with your organization. To
        call this operation, you must use the organization's management account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_health_service_status_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    async def disable_health_service_access_for_organization(
        self,
        x_amz_target: XAmzTargetDisableHealthServiceAccessForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables Health from working with Organizations. To call this operation, you must sign in to the
        organization's management account. For more information, see Aggregating Health events in the Health User Guide.
        This operation doesn't remove the service-linked role from the management account in your organization. You must
        use the IAM console, API, or Command Line Interface (CLI) to remove the service-linked role. For more
        information, see Deleting a Service-Linked Role in the IAM User Guide. You can also disable the organizational
        feature by using the Organizations DisableAWSServiceAccess API operation. After you call this operation, Health
        stops aggregating events for all other Amazon Web Services accounts in your organization. If you call the Health
        API operations for organizational view, Health returns an error. Health continues to aggregate health events for
        your Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_health_service_access_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    async def enable_health_service_access_for_organization(
        self,
        x_amz_target: XAmzTargetEnableHealthServiceAccessForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables Health to work with Organizations. You can use the organizational view feature to aggregate events
        from all Amazon Web Services accounts in your organization in a centralized location. This operation also
        creates a service-linked role for the management account in the organization. To call this operation, you must
        meet the following requirements: You must have a Business, Enterprise On-Ramp, or Enterprise Support plan from
        Amazon Web Services Support to use the Health API. If you call the Health API from an Amazon Web Services
        account that doesn't have a Business, Enterprise On-Ramp, or Enterprise Support plan, you receive a
        SubscriptionRequiredException error. You must have permission to call this operation from the organization's
        management account. For example IAM policies, see Health identity-based policy examples. If you don't have the
        required support plan, you can instead use the Health console to enable the organizational view feature. For
        more information, see Aggregating Health events in the Health User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_health_service_access_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAwsHealthApisAndNotificationsWithRawResponse:
        return self._with_raw_response


class AwsHealthApisAndNotificationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_affected_accounts_for_organization(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeAffectedAccountsForOrganizationErrorBody]:
        """Returns a list of accounts in the organization from Organizations that are affected by the provided event.
        For more information about the different types of Health events, see Event. Before you can call this operation,
        you must first enable Health to work with Organizations. To do this, call the
        EnableHealthServiceAccessForOrganization operation from your organization's management account. This API
        operation uses pagination. Specify the nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAffectedAccountsForOrganization"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_affected_accounts_for_organization_error_mapper,
            request_options=request_options,
        )

    def describe_affected_entities(
        self,
        x_amz_target: XAmzTargetDescribeAffectedEntitiesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAffectedEntitiesErrorBody]:
        """Returns a list of entities that have been affected by the specified events, based on the specified filter
        criteria. Entities can refer to individual customer resources, groups of customer resources, or any other
        construct, depending on the Amazon Web Services service. Events that have impact beyond that of the affected
        entities, or where the extent of impact is unknown, include at least one entity indicating this. At least one
        event ARN is required. This API operation uses pagination. Specify the nextToken parameter in the next request
        to return more results. This operation supports resource-level permissions. You can use this operation to allow
        or deny access to specific Health events. For more information, see Resource- and action-based conditions in the
        Health User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAffectedEntities"),
            headers=[
                param[XAmzTargetDescribeAffectedEntitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_affected_entities_error_mapper,
            request_options=request_options,
        )

    def describe_affected_entities_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeAffectedEntitiesForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAffectedEntitiesForOrganizationErrorBody]:
        """Returns a list of entities that have been affected by one or more events for one or more accounts in your
        organization in Organizations, based on the filter criteria. Entities can refer to individual customer
        resources, groups of customer resources, or any other construct, depending on the Amazon Web Services service.
        At least one event Amazon Resource Name (ARN) and account ID are required. Before you can call this operation,
        you must first enable Health to work with Organizations. To do this, call the
        EnableHealthServiceAccessForOrganization operation from your organization's management account. This API
        operation uses pagination. Specify the nextToken parameter in the next request to return more results. This
        operation doesn't support resource-level permissions. You can't use this operation to allow or deny access to
        specific Health events. For more information, see Resource- and action-based conditions in the Health User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAffectedEntitiesForOrganization"),
            headers=[
                param[XAmzTargetDescribeAffectedEntitiesForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_affected_entities_for_organization_error_mapper,
            request_options=request_options,
        )

    def describe_entity_aggregates(
        self,
        x_amz_target: XAmzTargetDescribeEntityAggregatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the number of entities that are affected by each of the specified events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEntityAggregates"),
            headers=[
                param[XAmzTargetDescribeEntityAggregatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_event_aggregates(
        self,
        x_amz_target: XAmzTargetDescribeEventAggregatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventAggregatesErrorBody]:
        """Returns the number of events of each event type (issue, scheduled change, and account notification). If no
        filter is specified, the counts of all events in each category are returned. This API operation uses pagination.
        Specify the nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventAggregates"),
            headers=[
                param[XAmzTargetDescribeEventAggregatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_event_aggregates_error_mapper,
            request_options=request_options,
        )

    def describe_event_details(
        self, x_amz_target: XAmzTargetDescribeEventDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeEventDetailsErrorBody]:
        """Returns detailed information about one or more specified events. Information includes standard event data
        (Amazon Web Services Region, service, and so on, as returned by DescribeEvents), a detailed event description,
        and possible additional metadata that depends upon the nature of the event. Affected entities are not included.
        To retrieve the entities, use the DescribeAffectedEntities operation. If a specified event can't be retrieved,
        an error message is returned for that event. This operation supports resource-level permissions. You can use
        this operation to allow or deny access to specific Health events. For more information, see Resource- and
        action-based conditions in the Health User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventDetails"),
            headers=[
                param[XAmzTargetDescribeEventDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_event_details_error_mapper,
            request_options=request_options,
        )

    def describe_event_details_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeEventDetailsForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventDetailsForOrganizationErrorBody]:
        """Returns detailed information about one or more specified events for one or more Amazon Web Services accounts
        in your organization. This information includes standard event data (such as the Amazon Web Services Region and
        service), an event description, and (depending on the event) possible metadata. This operation doesn't return
        affected entities, such as the resources related to the event. To return affected entities, use the
        DescribeAffectedEntitiesForOrganization operation. Before you can call this operation, you must first enable
        Health to work with Organizations. To do this, call the EnableHealthServiceAccessForOrganization operation from
        your organization's management account. When you call the DescribeEventDetailsForOrganization operation, specify
        the organizationEventDetailFilters object in the request. Depending on the Health event type, note the following
        differences: To return event details for a public event, you must specify a null value for the awsAccountId
        parameter. If you specify an account ID for a public event, Health returns an error message because public
        events aren't specific to an account. To return event details for an event that is specific to an account i

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventDetailsForOrganization"),
            headers=[
                param[XAmzTargetDescribeEventDetailsForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_event_details_for_organization_error_mapper,
            request_options=request_options,
        )

    def describe_event_types(
        self, x_amz_target: XAmzTargetDescribeEventTypesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeEventTypesErrorBody]:
        """Returns the event types that meet the specified filter criteria. You can use this API operation to find
        information about the Health event, such as the category, Amazon Web Services service, and event code. The
        metadata for each event appears in the EventType object. If you don't specify a filter criteria, the API
        operation returns all event types, in no particular order. This API operation uses pagination. Specify the
        nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventTypes"),
            headers=[
                param[XAmzTargetDescribeEventTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_event_types_error_mapper,
            request_options=request_options,
        )

    def describe_events(
        self, x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeEventsErrorBody]:
        """Returns information about events that meet the specified filter criteria. Events are returned in a summary
        form and do not include the detailed description, any additional metadata that depends on the event type, or any
        affected resources. To retrieve that information, use the DescribeEventDetails and DescribeAffectedEntities
        operations. If no filter criteria are specified, all events are returned. Results are sorted by
        lastModifiedTime, starting with the most recent event. When you call the DescribeEvents operation and specify an
        entity for the entityValues parameter, Health might return public events that aren't specific to that resource.
        For example, if you call DescribeEvents and specify an ID for an Amazon Elastic Compute Cloud (Amazon EC2)
        instance, Health might return events that aren't specific to that resource or service. To get events that are
        specific to a service, use the services parameter in the filter object. For more information, see Event. This
        API operation uses pagination. Specify the nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEvents"),
            headers=[
                param[XAmzTargetDescribeEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_events_error_mapper,
            request_options=request_options,
        )

    def describe_events_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeEventsForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventsForOrganizationErrorBody]:
        """Returns information about events across your organization in Organizations. You can use thefilters parameter
        to specify the events that you want to return. Events are returned in a summary form and don't include the
        affected accounts, detailed description, any additional metadata that depends on the event type, or any affected
        resources. To retrieve that information, use the following operations: DescribeAffectedAccountsForOrganization
        DescribeEventDetailsForOrganization DescribeAffectedEntitiesForOrganization If you don't specify a filter, the
        DescribeEventsForOrganizations returns all events across your organization. Results are sorted by
        lastModifiedTime, starting with the most recent event. For more information about the different types of Health
        events, see Event. Before you can call this operation, you must first enable Health to work with Organizations.
        To do this, call the EnableHealthServiceAccessForOrganization operation from your organization's management
        account. This API operation uses pagination. Specify the nextToken parameter in the next request to return more
        results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventsForOrganization"),
            headers=[
                param[XAmzTargetDescribeEventsForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_events_for_organization_error_mapper,
            request_options=request_options,
        )

    def describe_health_service_status_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeHealthServiceStatusForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This operation provides status information on enabling or disabling Health to work with your organization. To
        call this operation, you must use the organization's management account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeHealthServiceStatusForOrganization"),
            headers=[
                param[XAmzTargetDescribeHealthServiceStatusForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disable_health_service_access_for_organization(
        self,
        x_amz_target: XAmzTargetDisableHealthServiceAccessForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableHealthServiceAccessForOrganizationErrorBody]:
        """Disables Health from working with Organizations. To call this operation, you must sign in to the
        organization's management account. For more information, see Aggregating Health events in the Health User Guide.
        This operation doesn't remove the service-linked role from the management account in your organization. You must
        use the IAM console, API, or Command Line Interface (CLI) to remove the service-linked role. For more
        information, see Deleting a Service-Linked Role in the IAM User Guide. You can also disable the organizational
        feature by using the Organizations DisableAWSServiceAccess API operation. After you call this operation, Health
        stops aggregating events for all other Amazon Web Services accounts in your organization. If you call the Health
        API operations for organizational view, Health returns an error. Health continues to aggregate health events for
        your Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableHealthServiceAccessForOrganization"),
            headers=[
                param[XAmzTargetDisableHealthServiceAccessForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_health_service_access_for_organization_error_mapper,
            request_options=request_options,
        )

    def enable_health_service_access_for_organization(
        self,
        x_amz_target: XAmzTargetEnableHealthServiceAccessForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableHealthServiceAccessForOrganizationErrorBody]:
        """Enables Health to work with Organizations. You can use the organizational view feature to aggregate events
        from all Amazon Web Services accounts in your organization in a centralized location. This operation also
        creates a service-linked role for the management account in the organization. To call this operation, you must
        meet the following requirements: You must have a Business, Enterprise On-Ramp, or Enterprise Support plan from
        Amazon Web Services Support to use the Health API. If you call the Health API from an Amazon Web Services
        account that doesn't have a Business, Enterprise On-Ramp, or Enterprise Support plan, you receive a
        SubscriptionRequiredException error. You must have permission to call this operation from the organization's
        management account. For example IAM policies, see Health identity-based policy examples. If you don't have the
        required support plan, you can instead use the Health console to enable the organizational view feature. For
        more information, see Aggregating Health events in the Health User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableHealthServiceAccessForOrganization"),
            headers=[
                param[XAmzTargetEnableHealthServiceAccessForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_health_service_access_for_organization_error_mapper,
            request_options=request_options,
        )


class AsyncAwsHealthApisAndNotificationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_affected_accounts_for_organization(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeAffectedAccountsForOrganizationErrorBody]:
        """Returns a list of accounts in the organization from Organizations that are affected by the provided event.
        For more information about the different types of Health events, see Event. Before you can call this operation,
        you must first enable Health to work with Organizations. To do this, call the
        EnableHealthServiceAccessForOrganization operation from your organization's management account. This API
        operation uses pagination. Specify the nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAffectedAccountsForOrganization"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_affected_accounts_for_organization_error_mapper,
            request_options=request_options,
        )

    async def describe_affected_entities(
        self,
        x_amz_target: XAmzTargetDescribeAffectedEntitiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAffectedEntitiesErrorBody]:
        """Returns a list of entities that have been affected by the specified events, based on the specified filter
        criteria. Entities can refer to individual customer resources, groups of customer resources, or any other
        construct, depending on the Amazon Web Services service. Events that have impact beyond that of the affected
        entities, or where the extent of impact is unknown, include at least one entity indicating this. At least one
        event ARN is required. This API operation uses pagination. Specify the nextToken parameter in the next request
        to return more results. This operation supports resource-level permissions. You can use this operation to allow
        or deny access to specific Health events. For more information, see Resource- and action-based conditions in the
        Health User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAffectedEntities"),
            headers=[
                param[XAmzTargetDescribeAffectedEntitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_affected_entities_error_mapper,
            request_options=request_options,
        )

    async def describe_affected_entities_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeAffectedEntitiesForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAffectedEntitiesForOrganizationErrorBody]:
        """Returns a list of entities that have been affected by one or more events for one or more accounts in your
        organization in Organizations, based on the filter criteria. Entities can refer to individual customer
        resources, groups of customer resources, or any other construct, depending on the Amazon Web Services service.
        At least one event Amazon Resource Name (ARN) and account ID are required. Before you can call this operation,
        you must first enable Health to work with Organizations. To do this, call the
        EnableHealthServiceAccessForOrganization operation from your organization's management account. This API
        operation uses pagination. Specify the nextToken parameter in the next request to return more results. This
        operation doesn't support resource-level permissions. You can't use this operation to allow or deny access to
        specific Health events. For more information, see Resource- and action-based conditions in the Health User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAffectedEntitiesForOrganization"),
            headers=[
                param[XAmzTargetDescribeAffectedEntitiesForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_affected_entities_for_organization_error_mapper,
            request_options=request_options,
        )

    async def describe_entity_aggregates(
        self,
        x_amz_target: XAmzTargetDescribeEntityAggregatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the number of entities that are affected by each of the specified events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEntityAggregates"),
            headers=[
                param[XAmzTargetDescribeEntityAggregatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_event_aggregates(
        self,
        x_amz_target: XAmzTargetDescribeEventAggregatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventAggregatesErrorBody]:
        """Returns the number of events of each event type (issue, scheduled change, and account notification). If no
        filter is specified, the counts of all events in each category are returned. This API operation uses pagination.
        Specify the nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventAggregates"),
            headers=[
                param[XAmzTargetDescribeEventAggregatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_event_aggregates_error_mapper,
            request_options=request_options,
        )

    async def describe_event_details(
        self,
        x_amz_target: XAmzTargetDescribeEventDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventDetailsErrorBody]:
        """Returns detailed information about one or more specified events. Information includes standard event data
        (Amazon Web Services Region, service, and so on, as returned by DescribeEvents), a detailed event description,
        and possible additional metadata that depends upon the nature of the event. Affected entities are not included.
        To retrieve the entities, use the DescribeAffectedEntities operation. If a specified event can't be retrieved,
        an error message is returned for that event. This operation supports resource-level permissions. You can use
        this operation to allow or deny access to specific Health events. For more information, see Resource- and
        action-based conditions in the Health User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventDetails"),
            headers=[
                param[XAmzTargetDescribeEventDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_event_details_error_mapper,
            request_options=request_options,
        )

    async def describe_event_details_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeEventDetailsForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventDetailsForOrganizationErrorBody]:
        """Returns detailed information about one or more specified events for one or more Amazon Web Services accounts
        in your organization. This information includes standard event data (such as the Amazon Web Services Region and
        service), an event description, and (depending on the event) possible metadata. This operation doesn't return
        affected entities, such as the resources related to the event. To return affected entities, use the
        DescribeAffectedEntitiesForOrganization operation. Before you can call this operation, you must first enable
        Health to work with Organizations. To do this, call the EnableHealthServiceAccessForOrganization operation from
        your organization's management account. When you call the DescribeEventDetailsForOrganization operation, specify
        the organizationEventDetailFilters object in the request. Depending on the Health event type, note the following
        differences: To return event details for a public event, you must specify a null value for the awsAccountId
        parameter. If you specify an account ID for a public event, Health returns an error message because public
        events aren't specific to an account. To return event details for an event that is specific to an account i

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventDetailsForOrganization"),
            headers=[
                param[XAmzTargetDescribeEventDetailsForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_event_details_for_organization_error_mapper,
            request_options=request_options,
        )

    async def describe_event_types(
        self,
        x_amz_target: XAmzTargetDescribeEventTypesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventTypesErrorBody]:
        """Returns the event types that meet the specified filter criteria. You can use this API operation to find
        information about the Health event, such as the category, Amazon Web Services service, and event code. The
        metadata for each event appears in the EventType object. If you don't specify a filter criteria, the API
        operation returns all event types, in no particular order. This API operation uses pagination. Specify the
        nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventTypes"),
            headers=[
                param[XAmzTargetDescribeEventTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_event_types_error_mapper,
            request_options=request_options,
        )

    async def describe_events(
        self, x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeEventsErrorBody]:
        """Returns information about events that meet the specified filter criteria. Events are returned in a summary
        form and do not include the detailed description, any additional metadata that depends on the event type, or any
        affected resources. To retrieve that information, use the DescribeEventDetails and DescribeAffectedEntities
        operations. If no filter criteria are specified, all events are returned. Results are sorted by
        lastModifiedTime, starting with the most recent event. When you call the DescribeEvents operation and specify an
        entity for the entityValues parameter, Health might return public events that aren't specific to that resource.
        For example, if you call DescribeEvents and specify an ID for an Amazon Elastic Compute Cloud (Amazon EC2)
        instance, Health might return events that aren't specific to that resource or service. To get events that are
        specific to a service, use the services parameter in the filter object. For more information, see Event. This
        API operation uses pagination. Specify the nextToken parameter in the next request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEvents"),
            headers=[
                param[XAmzTargetDescribeEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_events_error_mapper,
            request_options=request_options,
        )

    async def describe_events_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeEventsForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventsForOrganizationErrorBody]:
        """Returns information about events across your organization in Organizations. You can use thefilters parameter
        to specify the events that you want to return. Events are returned in a summary form and don't include the
        affected accounts, detailed description, any additional metadata that depends on the event type, or any affected
        resources. To retrieve that information, use the following operations: DescribeAffectedAccountsForOrganization
        DescribeEventDetailsForOrganization DescribeAffectedEntitiesForOrganization If you don't specify a filter, the
        DescribeEventsForOrganizations returns all events across your organization. Results are sorted by
        lastModifiedTime, starting with the most recent event. For more information about the different types of Health
        events, see Event. Before you can call this operation, you must first enable Health to work with Organizations.
        To do this, call the EnableHealthServiceAccessForOrganization operation from your organization's management
        account. This API operation uses pagination. Specify the nextToken parameter in the next request to return more
        results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventsForOrganization"),
            headers=[
                param[XAmzTargetDescribeEventsForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_events_for_organization_error_mapper,
            request_options=request_options,
        )

    async def describe_health_service_status_for_organization(
        self,
        x_amz_target: XAmzTargetDescribeHealthServiceStatusForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This operation provides status information on enabling or disabling Health to work with your organization. To
        call this operation, you must use the organization's management account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeHealthServiceStatusForOrganization"),
            headers=[
                param[XAmzTargetDescribeHealthServiceStatusForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disable_health_service_access_for_organization(
        self,
        x_amz_target: XAmzTargetDisableHealthServiceAccessForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableHealthServiceAccessForOrganizationErrorBody]:
        """Disables Health from working with Organizations. To call this operation, you must sign in to the
        organization's management account. For more information, see Aggregating Health events in the Health User Guide.
        This operation doesn't remove the service-linked role from the management account in your organization. You must
        use the IAM console, API, or Command Line Interface (CLI) to remove the service-linked role. For more
        information, see Deleting a Service-Linked Role in the IAM User Guide. You can also disable the organizational
        feature by using the Organizations DisableAWSServiceAccess API operation. After you call this operation, Health
        stops aggregating events for all other Amazon Web Services accounts in your organization. If you call the Health
        API operations for organizational view, Health returns an error. Health continues to aggregate health events for
        your Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableHealthServiceAccessForOrganization"),
            headers=[
                param[XAmzTargetDisableHealthServiceAccessForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_health_service_access_for_organization_error_mapper,
            request_options=request_options,
        )

    async def enable_health_service_access_for_organization(
        self,
        x_amz_target: XAmzTargetEnableHealthServiceAccessForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableHealthServiceAccessForOrganizationErrorBody]:
        """Enables Health to work with Organizations. You can use the organizational view feature to aggregate events
        from all Amazon Web Services accounts in your organization in a centralized location. This operation also
        creates a service-linked role for the management account in the organization. To call this operation, you must
        meet the following requirements: You must have a Business, Enterprise On-Ramp, or Enterprise Support plan from
        Amazon Web Services Support to use the Health API. If you call the Health API from an Amazon Web Services
        account that doesn't have a Business, Enterprise On-Ramp, or Enterprise Support plan, you receive a
        SubscriptionRequiredException error. You must have permission to call this operation from the organization's
        management account. For example IAM policies, see Health identity-based policy examples. If you don't have the
        required support plan, you can instead use the Health console to enable the organizational view feature. For
        more information, see Aggregating Health events in the Health User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableHealthServiceAccessForOrganization"),
            headers=[
                param[XAmzTargetEnableHealthServiceAccessForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_health_service_access_for_organization_error_mapper,
            request_options=request_options,
        )
