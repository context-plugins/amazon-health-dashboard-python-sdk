<!-- Generated file — do not edit; regenerated with the SDK. -->

# AwsHealthApisAndNotifications — operations

Accessor: `client.aws_health_apis_and_notifications` · Source: `amazon_health_dashboard/apis/aws_health_apis_and_notifications.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.aws_health_apis_and_notifications.describe_affected_accounts_for_organization

- **Route**: `POST /#DescribeAffectedAccountsForOrganization`
- **Auth**: `sigv4`
- **Signature**: `def describe_affected_accounts_for_organization(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAffectedAccountsForOrganizationErrorBody]`
- **Error**: `DescribeAffectedAccountsForOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_health_dashboard/models/enums/x_amz_target.py` |
| `DescribeAffectedAccountsForOrganizationErrorBody` | `amazon_health_dashboard/errors/describe_affected_accounts_for_organization_error.py` |

### client.aws_health_apis_and_notifications.describe_affected_entities

- **Route**: `POST /#DescribeAffectedEntities`
- **Auth**: `sigv4`
- **Signature**: `def describe_affected_entities(x_amz_target: XAmzTargetDescribeAffectedEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAffectedEntitiesErrorBody]`
- **Error**: `DescribeAffectedEntitiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAffectedEntitiesOrStr` | `amazon_health_dashboard/models/enums/x_amz_target_describe_affected_entities.py` |
| `DescribeAffectedEntitiesErrorBody` | `amazon_health_dashboard/errors/describe_affected_entities_error.py` |

### client.aws_health_apis_and_notifications.describe_affected_entities_for_organization

- **Route**: `POST /#DescribeAffectedEntitiesForOrganization`
- **Auth**: `sigv4`
- **Signature**: `def describe_affected_entities_for_organization(x_amz_target: XAmzTargetDescribeAffectedEntitiesForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAffectedEntitiesForOrganizationErrorBody]`
- **Error**: `DescribeAffectedEntitiesForOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAffectedEntitiesForOrganizationOrStr` | `amazon_health_dashboard/models/enums/x_amz_target_describe_affected_entities_for_organization.py` |
| `DescribeAffectedEntitiesForOrganizationErrorBody` | `amazon_health_dashboard/errors/describe_affected_entities_for_organization_error.py` |

### client.aws_health_apis_and_notifications.describe_entity_aggregates

- **Route**: `POST /#DescribeEntityAggregates`
- **Auth**: `sigv4`
- **Signature**: `def describe_entity_aggregates(x_amz_target: XAmzTargetDescribeEntityAggregatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEntityAggregatesOrStr` | `amazon_health_dashboard/models/enums/x_amz_target_describe_entity_aggregates.py` |

### client.aws_health_apis_and_notifications.describe_event_aggregates

- **Route**: `POST /#DescribeEventAggregates`
- **Auth**: `sigv4`
- **Signature**: `def describe_event_aggregates(x_amz_target: XAmzTargetDescribeEventAggregatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEventAggregatesErrorBody]`
- **Error**: `DescribeEventAggregatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEventAggregatesOrStr` | `amazon_health_dashboard/models/enums/x_amz_target_describe_event_aggregates.py` |
| `DescribeEventAggregatesErrorBody` | `amazon_health_dashboard/errors/describe_event_aggregates_error.py` |

### client.aws_health_apis_and_notifications.describe_event_details

- **Route**: `POST /#DescribeEventDetails`
- **Auth**: `sigv4`
- **Signature**: `def describe_event_details(x_amz_target: XAmzTargetDescribeEventDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEventDetailsErrorBody]`
- **Error**: `DescribeEventDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEventDetailsOrStr` | `amazon_health_dashboard/models/enums/x_amz_target_describe_event_details.py` |
| `DescribeEventDetailsErrorBody` | `amazon_health_dashboard/errors/describe_event_details_error.py` |

### client.aws_health_apis_and_notifications.describe_event_details_for_organization

- **Route**: `POST /#DescribeEventDetailsForOrganization`
- **Auth**: `sigv4`
- **Signature**: `def describe_event_details_for_organization(x_amz_target: XAmzTargetDescribeEventDetailsForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEventDetailsForOrganizationErrorBody]`
- **Error**: `DescribeEventDetailsForOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEventDetailsForOrganizationOrStr` | `amazon_health_dashboard/models/enums/x_amz_target_describe_event_details_for_organization.py` |
| `DescribeEventDetailsForOrganizationErrorBody` | `amazon_health_dashboard/errors/describe_event_details_for_organization_error.py` |

### client.aws_health_apis_and_notifications.describe_event_types

- **Route**: `POST /#DescribeEventTypes`
- **Auth**: `sigv4`
- **Signature**: `def describe_event_types(x_amz_target: XAmzTargetDescribeEventTypesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEventTypesErrorBody]`
- **Error**: `DescribeEventTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEventTypesOrStr` | `amazon_health_dashboard/models/enums/x_amz_target_describe_event_types.py` |
| `DescribeEventTypesErrorBody` | `amazon_health_dashboard/errors/describe_event_types_error.py` |

### client.aws_health_apis_and_notifications.describe_events

- **Route**: `POST /#DescribeEvents`
- **Auth**: `sigv4`
- **Signature**: `def describe_events(x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEventsErrorBody]`
- **Error**: `DescribeEventsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEventsOrStr` | `amazon_health_dashboard/models/enums/x_amz_target_describe_events.py` |
| `DescribeEventsErrorBody` | `amazon_health_dashboard/errors/describe_events_error.py` |

### client.aws_health_apis_and_notifications.describe_events_for_organization

- **Route**: `POST /#DescribeEventsForOrganization`
- **Auth**: `sigv4`
- **Signature**: `def describe_events_for_organization(x_amz_target: XAmzTargetDescribeEventsForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEventsForOrganizationErrorBody]`
- **Error**: `DescribeEventsForOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEventsForOrganizationOrStr` | `amazon_health_dashboard/models/enums/x_amz_target_describe_events_for_organization.py` |
| `DescribeEventsForOrganizationErrorBody` | `amazon_health_dashboard/errors/describe_events_for_organization_error.py` |

### client.aws_health_apis_and_notifications.describe_health_service_status_for_organization

- **Route**: `POST /#DescribeHealthServiceStatusForOrganization`
- **Auth**: `sigv4`
- **Signature**: `def describe_health_service_status_for_organization(x_amz_target: XAmzTargetDescribeHealthServiceStatusForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeHealthServiceStatusForOrganizationOrStr` | `amazon_health_dashboard/models/enums/x_amz_target_describe_health_service_status_for_organization.py` |

### client.aws_health_apis_and_notifications.disable_health_service_access_for_organization

- **Route**: `POST /#DisableHealthServiceAccessForOrganization`
- **Auth**: `sigv4`
- **Signature**: `def disable_health_service_access_for_organization(x_amz_target: XAmzTargetDisableHealthServiceAccessForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableHealthServiceAccessForOrganizationErrorBody]`
- **Error**: `DisableHealthServiceAccessForOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisableHealthServiceAccessForOrganizationOrStr` | `amazon_health_dashboard/models/enums/x_amz_target_disable_health_service_access_for_organization.py` |
| `DisableHealthServiceAccessForOrganizationErrorBody` | `amazon_health_dashboard/errors/disable_health_service_access_for_organization_error.py` |

### client.aws_health_apis_and_notifications.enable_health_service_access_for_organization

- **Route**: `POST /#EnableHealthServiceAccessForOrganization`
- **Auth**: `sigv4`
- **Signature**: `def enable_health_service_access_for_organization(x_amz_target: XAmzTargetEnableHealthServiceAccessForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableHealthServiceAccessForOrganizationErrorBody]`
- **Error**: `EnableHealthServiceAccessForOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEnableHealthServiceAccessForOrganizationOrStr` | `amazon_health_dashboard/models/enums/x_amz_target_enable_health_service_access_for_organization.py` |
| `EnableHealthServiceAccessForOrganizationErrorBody` | `amazon_health_dashboard/errors/enable_health_service_access_for_organization_error.py` |

