<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_health_dashboard/apis/operations.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.describe_entity_aggregates_for_organization

- **Route**: `POST /#DescribeEntityAggregatesForOrganization`
- **Auth**: `sigv4`
- **Signature**: `def describe_entity_aggregates_for_organization(x_amz_target: XAmzTargetAwsHealthApIsAndNotificationsOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetAwsHealthApIsAndNotificationsOperationsApiOrStr` | `amazon_health_dashboard/models/enums/x_amz_target_aws_health_ap_is_and_notifications_operations_api.py` |

### client.operations.describe_service_lifecycle

- **Route**: `POST /#DescribeServiceLifecycle`
- **Auth**: `sigv4`
- **Signature**: `def describe_service_lifecycle(x_amz_target: XAmzTargetDescribeServiceLifecycleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeServiceLifecycleErrorBody]`
- **Error**: `DescribeServiceLifecycleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeServiceLifecycleOrStr` | `amazon_health_dashboard/models/enums/x_amz_target_describe_service_lifecycle.py` |
| `DescribeServiceLifecycleErrorBody` | `amazon_health_dashboard/errors/describe_service_lifecycle_error.py` |

