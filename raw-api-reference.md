# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonHealthDashboardClient](amazon_health_dashboard/client.py)

## AwsHealthApisAndNotifications

> Source: [AwsHealthApisAndNotifications](amazon_health_dashboard/apis/aws_health_apis_and_notifications.py)

<details>
<summary><code>def describe_affected_accounts_for_organization(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAffectedAccountsForOrganizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of accounts in the organization from Organizations that are affected by the provided event. For more information about the different types of Health events, see Event. Before you can call this operation, you must first enable Health to work with Organizations. To do this, call the EnableHealthServiceAccessForOrganization operation from your organization's management account. This API operation uses pagination. Specify the nextToken parameter in the next request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_health_apis_and_notifications.with_raw_response.describe_affected_accounts_for_organization(
    XAmzTarget.AWS_HEALTH_20160804_DESCRIBE_AFFECTED_ACCOUNTS_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAffectedAccountsForOrganizationErrorBody
```

**Async**

```python
result = await async_client.aws_health_apis_and_notifications.with_raw_response.describe_affected_accounts_for_organization(
    XAmzTarget.AWS_HEALTH_20160804_DESCRIBE_AFFECTED_ACCOUNTS_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAffectedAccountsForOrganizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_health_dashboard/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_health_dashboard/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_health_dashboard/core/results.py)&#91;None, [DescribeAffectedAccountsForOrganizationErrorBody](amazon_health_dashboard/errors/describe_affected_accounts_for_organization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAffectedAccountsForOrganizationErrorBody](amazon_health_dashboard/errors/describe_affected_accounts_for_organization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_affected_entities(x_amz_target: XAmzTargetDescribeAffectedEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAffectedEntitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of entities that have been affected by the specified events, based on the specified filter criteria. Entities can refer to individual customer resources, groups of customer resources, or any other construct, depending on the Amazon Web Services service. Events that have impact beyond that of the affected entities, or where the extent of impact is unknown, include at least one entity indicating this. At least one event ARN is required. This API operation uses pagination. Specify the nextToken parameter in the next request to return more results. This operation supports resource-level permissions. You can use this operation to allow or deny access to specific Health events. For more information, see Resource- and action-based conditions in the Health User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_health_apis_and_notifications.with_raw_response.describe_affected_entities(
    XAmzTargetDescribeAffectedEntities.AWS_HEALTH_20160804_DESCRIBE_AFFECTED_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAffectedEntitiesErrorBody
```

**Async**

```python
result = await async_client.aws_health_apis_and_notifications.with_raw_response.describe_affected_entities(
    XAmzTargetDescribeAffectedEntities.AWS_HEALTH_20160804_DESCRIBE_AFFECTED_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAffectedEntitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAffectedEntitiesOrStr](amazon_health_dashboard/models/enums/x_amz_target_describe_affected_entities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_health_dashboard/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_health_dashboard/core/results.py)&#91;None, [DescribeAffectedEntitiesErrorBody](amazon_health_dashboard/errors/describe_affected_entities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAffectedEntitiesErrorBody](amazon_health_dashboard/errors/describe_affected_entities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_affected_entities_for_organization(x_amz_target: XAmzTargetDescribeAffectedEntitiesForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAffectedEntitiesForOrganizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of entities that have been affected by one or more events for one or more accounts in your organization in Organizations, based on the filter criteria. Entities can refer to individual customer resources, groups of customer resources, or any other construct, depending on the Amazon Web Services service. At least one event Amazon Resource Name (ARN) and account ID are required. Before you can call this operation, you must first enable Health to work with Organizations. To do this, call the EnableHealthServiceAccessForOrganization operation from your organization's management account. This API operation uses pagination. Specify the nextToken parameter in the next request to return more results. This operation doesn't support resource-level permissions. You can't use this operation to allow or deny access to specific Health events. For more information, see Resource- and action-based conditions in the Health User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_health_apis_and_notifications.with_raw_response.describe_affected_entities_for_organization(
    XAmzTargetDescribeAffectedEntitiesForOrganization.AWS_HEALTH_20160804_DESCRIBE_AFFECTED_ENTITIES_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAffectedEntitiesForOrganizationErrorBody
```

**Async**

```python
result = await async_client.aws_health_apis_and_notifications.with_raw_response.describe_affected_entities_for_organization(
    XAmzTargetDescribeAffectedEntitiesForOrganization.AWS_HEALTH_20160804_DESCRIBE_AFFECTED_ENTITIES_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAffectedEntitiesForOrganizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAffectedEntitiesForOrganizationOrStr](amazon_health_dashboard/models/enums/x_amz_target_describe_affected_entities_for_organization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_health_dashboard/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_health_dashboard/core/results.py)&#91;None, [DescribeAffectedEntitiesForOrganizationErrorBody](amazon_health_dashboard/errors/describe_affected_entities_for_organization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAffectedEntitiesForOrganizationErrorBody](amazon_health_dashboard/errors/describe_affected_entities_for_organization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_entity_aggregates(x_amz_target: XAmzTargetDescribeEntityAggregatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the number of entities that are affected by each of the specified events.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_health_apis_and_notifications.with_raw_response.describe_entity_aggregates(
    XAmzTargetDescribeEntityAggregates.AWS_HEALTH_20160804_DESCRIBE_ENTITY_AGGREGATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.aws_health_apis_and_notifications.with_raw_response.describe_entity_aggregates(
    XAmzTargetDescribeEntityAggregates.AWS_HEALTH_20160804_DESCRIBE_ENTITY_AGGREGATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEntityAggregatesOrStr](amazon_health_dashboard/models/enums/x_amz_target_describe_entity_aggregates.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_health_dashboard/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_health_dashboard/core/results.py)&#91;None, [RawError](amazon_health_dashboard/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_health_dashboard/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_event_aggregates(x_amz_target: XAmzTargetDescribeEventAggregatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventAggregatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the number of events of each event type (issue, scheduled change, and account notification). If no filter is specified, the counts of all events in each category are returned. This API operation uses pagination. Specify the nextToken parameter in the next request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_health_apis_and_notifications.with_raw_response.describe_event_aggregates(
    XAmzTargetDescribeEventAggregates.AWS_HEALTH_20160804_DESCRIBE_EVENT_AGGREGATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventAggregatesErrorBody
```

**Async**

```python
result = await async_client.aws_health_apis_and_notifications.with_raw_response.describe_event_aggregates(
    XAmzTargetDescribeEventAggregates.AWS_HEALTH_20160804_DESCRIBE_EVENT_AGGREGATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventAggregatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEventAggregatesOrStr](amazon_health_dashboard/models/enums/x_amz_target_describe_event_aggregates.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_health_dashboard/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_health_dashboard/core/results.py)&#91;None, [DescribeEventAggregatesErrorBody](amazon_health_dashboard/errors/describe_event_aggregates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventAggregatesErrorBody](amazon_health_dashboard/errors/describe_event_aggregates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_event_details(x_amz_target: XAmzTargetDescribeEventDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed information about one or more specified events. Information includes standard event data (Amazon Web Services Region, service, and so on, as returned by DescribeEvents), a detailed event description, and possible additional metadata that depends upon the nature of the event. Affected entities are not included. To retrieve the entities, use the DescribeAffectedEntities operation. If a specified event can't be retrieved, an error message is returned for that event. This operation supports resource-level permissions. You can use this operation to allow or deny access to specific Health events. For more information, see Resource- and action-based conditions in the Health User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_health_apis_and_notifications.with_raw_response.describe_event_details(
    XAmzTargetDescribeEventDetails.AWS_HEALTH_20160804_DESCRIBE_EVENT_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventDetailsErrorBody
```

**Async**

```python
result = await async_client.aws_health_apis_and_notifications.with_raw_response.describe_event_details(
    XAmzTargetDescribeEventDetails.AWS_HEALTH_20160804_DESCRIBE_EVENT_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEventDetailsOrStr](amazon_health_dashboard/models/enums/x_amz_target_describe_event_details.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_health_dashboard/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_health_dashboard/core/results.py)&#91;None, [DescribeEventDetailsErrorBody](amazon_health_dashboard/errors/describe_event_details_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventDetailsErrorBody](amazon_health_dashboard/errors/describe_event_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_event_details_for_organization(x_amz_target: XAmzTargetDescribeEventDetailsForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventDetailsForOrganizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed information about one or more specified events for one or more Amazon Web Services accounts in your organization. This information includes standard event data (such as the Amazon Web Services Region and service), an event description, and (depending on the event) possible metadata. This operation doesn't return affected entities, such as the resources related to the event. To return affected entities, use the DescribeAffectedEntitiesForOrganization operation. Before you can call this operation, you must first enable Health to work with Organizations. To do this, call the EnableHealthServiceAccessForOrganization operation from your organization's management account. When you call the DescribeEventDetailsForOrganization operation, specify the organizationEventDetailFilters object in the request. Depending on the Health event type, note the following differences: To return event details for a public event, you must specify a null value for the awsAccountId parameter. If you specify an account ID for a public event, Health returns an error message because public events aren't specific to an account. To return event details for an event that is specific to an account i

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_health_apis_and_notifications.with_raw_response.describe_event_details_for_organization(
    XAmzTargetDescribeEventDetailsForOrganization.AWS_HEALTH_20160804_DESCRIBE_EVENT_DETAILS_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventDetailsForOrganizationErrorBody
```

**Async**

```python
result = await async_client.aws_health_apis_and_notifications.with_raw_response.describe_event_details_for_organization(
    XAmzTargetDescribeEventDetailsForOrganization.AWS_HEALTH_20160804_DESCRIBE_EVENT_DETAILS_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventDetailsForOrganizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEventDetailsForOrganizationOrStr](amazon_health_dashboard/models/enums/x_amz_target_describe_event_details_for_organization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_health_dashboard/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_health_dashboard/core/results.py)&#91;None, [DescribeEventDetailsForOrganizationErrorBody](amazon_health_dashboard/errors/describe_event_details_for_organization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventDetailsForOrganizationErrorBody](amazon_health_dashboard/errors/describe_event_details_for_organization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_event_types(x_amz_target: XAmzTargetDescribeEventTypesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the event types that meet the specified filter criteria. You can use this API operation to find information about the Health event, such as the category, Amazon Web Services service, and event code. The metadata for each event appears in the EventType object. If you don't specify a filter criteria, the API operation returns all event types, in no particular order. This API operation uses pagination. Specify the nextToken parameter in the next request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_health_apis_and_notifications.with_raw_response.describe_event_types(
    XAmzTargetDescribeEventTypes.AWS_HEALTH_20160804_DESCRIBE_EVENT_TYPES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventTypesErrorBody
```

**Async**

```python
result = await async_client.aws_health_apis_and_notifications.with_raw_response.describe_event_types(
    XAmzTargetDescribeEventTypes.AWS_HEALTH_20160804_DESCRIBE_EVENT_TYPES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEventTypesOrStr](amazon_health_dashboard/models/enums/x_amz_target_describe_event_types.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_health_dashboard/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_health_dashboard/core/results.py)&#91;None, [DescribeEventTypesErrorBody](amazon_health_dashboard/errors/describe_event_types_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventTypesErrorBody](amazon_health_dashboard/errors/describe_event_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_events(x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about events that meet the specified filter criteria. Events are returned in a summary form and do not include the detailed description, any additional metadata that depends on the event type, or any affected resources. To retrieve that information, use the DescribeEventDetails and DescribeAffectedEntities operations. If no filter criteria are specified, all events are returned. Results are sorted by lastModifiedTime, starting with the most recent event. When you call the DescribeEvents operation and specify an entity for the entityValues parameter, Health might return public events that aren't specific to that resource. For example, if you call DescribeEvents and specify an ID for an Amazon Elastic Compute Cloud (Amazon EC2) instance, Health might return events that aren't specific to that resource or service. To get events that are specific to a service, use the services parameter in the filter object. For more information, see Event. This API operation uses pagination. Specify the nextToken parameter in the next request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_health_apis_and_notifications.with_raw_response.describe_events(
    XAmzTargetDescribeEvents.AWS_HEALTH_20160804_DESCRIBE_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventsErrorBody
```

**Async**

```python
result = await async_client.aws_health_apis_and_notifications.with_raw_response.describe_events(
    XAmzTargetDescribeEvents.AWS_HEALTH_20160804_DESCRIBE_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEventsOrStr](amazon_health_dashboard/models/enums/x_amz_target_describe_events.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_health_dashboard/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_health_dashboard/core/results.py)&#91;None, [DescribeEventsErrorBody](amazon_health_dashboard/errors/describe_events_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventsErrorBody](amazon_health_dashboard/errors/describe_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_events_for_organization(x_amz_target: XAmzTargetDescribeEventsForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventsForOrganizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about events across your organization in Organizations. You can use thefilters parameter to specify the events that you want to return. Events are returned in a summary form and don't include the affected accounts, detailed description, any additional metadata that depends on the event type, or any affected resources. To retrieve that information, use the following operations: DescribeAffectedAccountsForOrganization DescribeEventDetailsForOrganization DescribeAffectedEntitiesForOrganization If you don't specify a filter, the DescribeEventsForOrganizations returns all events across your organization. Results are sorted by lastModifiedTime, starting with the most recent event. For more information about the different types of Health events, see Event. Before you can call this operation, you must first enable Health to work with Organizations. To do this, call the EnableHealthServiceAccessForOrganization operation from your organization's management account. This API operation uses pagination. Specify the nextToken parameter in the next request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_health_apis_and_notifications.with_raw_response.describe_events_for_organization(
    XAmzTargetDescribeEventsForOrganization.AWS_HEALTH_20160804_DESCRIBE_EVENTS_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventsForOrganizationErrorBody
```

**Async**

```python
result = await async_client.aws_health_apis_and_notifications.with_raw_response.describe_events_for_organization(
    XAmzTargetDescribeEventsForOrganization.AWS_HEALTH_20160804_DESCRIBE_EVENTS_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventsForOrganizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEventsForOrganizationOrStr](amazon_health_dashboard/models/enums/x_amz_target_describe_events_for_organization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_health_dashboard/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_health_dashboard/core/results.py)&#91;None, [DescribeEventsForOrganizationErrorBody](amazon_health_dashboard/errors/describe_events_for_organization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventsForOrganizationErrorBody](amazon_health_dashboard/errors/describe_events_for_organization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_health_service_status_for_organization(x_amz_target: XAmzTargetDescribeHealthServiceStatusForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation provides status information on enabling or disabling Health to work with your organization. To call this operation, you must use the organization's management account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_health_apis_and_notifications.with_raw_response.describe_health_service_status_for_organization(
    XAmzTargetDescribeHealthServiceStatusForOrganization.AWS_HEALTH_20160804_DESCRIBE_HEALTH_SERVICE_STATUS_FOR_ORGANIZATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.aws_health_apis_and_notifications.with_raw_response.describe_health_service_status_for_organization(
    XAmzTargetDescribeHealthServiceStatusForOrganization.AWS_HEALTH_20160804_DESCRIBE_HEALTH_SERVICE_STATUS_FOR_ORGANIZATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeHealthServiceStatusForOrganizationOrStr](amazon_health_dashboard/models/enums/x_amz_target_describe_health_service_status_for_organization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_health_dashboard/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_health_dashboard/core/results.py)&#91;None, [RawError](amazon_health_dashboard/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_health_dashboard/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_health_service_access_for_organization(x_amz_target: XAmzTargetDisableHealthServiceAccessForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableHealthServiceAccessForOrganizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables Health from working with Organizations. To call this operation, you must sign in to the organization's management account. For more information, see Aggregating Health events in the Health User Guide. This operation doesn't remove the service-linked role from the management account in your organization. You must use the IAM console, API, or Command Line Interface (CLI) to remove the service-linked role. For more information, see Deleting a Service-Linked Role in the IAM User Guide. You can also disable the organizational feature by using the Organizations DisableAWSServiceAccess API operation. After you call this operation, Health stops aggregating events for all other Amazon Web Services accounts in your organization. If you call the Health API operations for organizational view, Health returns an error. Health continues to aggregate health events for your Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_health_apis_and_notifications.with_raw_response.disable_health_service_access_for_organization(
    XAmzTargetDisableHealthServiceAccessForOrganization.AWS_HEALTH_20160804_DISABLE_HEALTH_SERVICE_ACCESS_FOR_ORGANIZATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableHealthServiceAccessForOrganizationErrorBody
```

**Async**

```python
result = await async_client.aws_health_apis_and_notifications.with_raw_response.disable_health_service_access_for_organization(
    XAmzTargetDisableHealthServiceAccessForOrganization.AWS_HEALTH_20160804_DISABLE_HEALTH_SERVICE_ACCESS_FOR_ORGANIZATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableHealthServiceAccessForOrganizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisableHealthServiceAccessForOrganizationOrStr](amazon_health_dashboard/models/enums/x_amz_target_disable_health_service_access_for_organization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_health_dashboard/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_health_dashboard/core/results.py)&#91;None, [DisableHealthServiceAccessForOrganizationErrorBody](amazon_health_dashboard/errors/disable_health_service_access_for_organization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableHealthServiceAccessForOrganizationErrorBody](amazon_health_dashboard/errors/disable_health_service_access_for_organization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_health_service_access_for_organization(x_amz_target: XAmzTargetEnableHealthServiceAccessForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableHealthServiceAccessForOrganizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables Health to work with Organizations. You can use the organizational view feature to aggregate events from all Amazon Web Services accounts in your organization in a centralized location. This operation also creates a service-linked role for the management account in the organization. To call this operation, you must meet the following requirements: You must have a Business, Enterprise On-Ramp, or Enterprise Support plan from Amazon Web Services Support to use the Health API. If you call the Health API from an Amazon Web Services account that doesn't have a Business, Enterprise On-Ramp, or Enterprise Support plan, you receive a SubscriptionRequiredException error. You must have permission to call this operation from the organization's management account. For example IAM policies, see Health identity-based policy examples. If you don't have the required support plan, you can instead use the Health console to enable the organizational view feature. For more information, see Aggregating Health events in the Health User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_health_apis_and_notifications.with_raw_response.enable_health_service_access_for_organization(
    XAmzTargetEnableHealthServiceAccessForOrganization.AWS_HEALTH_20160804_ENABLE_HEALTH_SERVICE_ACCESS_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableHealthServiceAccessForOrganizationErrorBody
```

**Async**

```python
result = await async_client.aws_health_apis_and_notifications.with_raw_response.enable_health_service_access_for_organization(
    XAmzTargetEnableHealthServiceAccessForOrganization.AWS_HEALTH_20160804_ENABLE_HEALTH_SERVICE_ACCESS_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableHealthServiceAccessForOrganizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableHealthServiceAccessForOrganizationOrStr](amazon_health_dashboard/models/enums/x_amz_target_enable_health_service_access_for_organization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_health_dashboard/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_health_dashboard/core/results.py)&#91;None, [EnableHealthServiceAccessForOrganizationErrorBody](amazon_health_dashboard/errors/enable_health_service_access_for_organization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableHealthServiceAccessForOrganizationErrorBody](amazon_health_dashboard/errors/enable_health_service_access_for_organization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_health_dashboard/apis/operations.py)

<details>
<summary><code>def describe_entity_aggregates_for_organization(x_amz_target: XAmzTargetAwsHealthApIsAndNotificationsOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of entity aggregates for your Organizations that are affected by each of the specified events.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_entity_aggregates_for_organization(
    XAmzTargetAwsHealthApIsAndNotificationsOperationsApi.AWS_HEALTH_20160804_DESCRIBE_ENTITY_AGGREGATES_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_entity_aggregates_for_organization(
    XAmzTargetAwsHealthApIsAndNotificationsOperationsApi.AWS_HEALTH_20160804_DESCRIBE_ENTITY_AGGREGATES_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsHealthApIsAndNotificationsOperationsApiOrStr](amazon_health_dashboard/models/enums/x_amz_target_aws_health_ap_is_and_notifications_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_health_dashboard/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_health_dashboard/core/results.py)&#91;None, [RawError](amazon_health_dashboard/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_health_dashboard/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_service_lifecycle(x_amz_target: XAmzTargetDescribeServiceLifecycleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeServiceLifecycleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns lifecycle information for Amazon Web Services services, including end-of-life dates, version recommendations, and lifecycle events.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_service_lifecycle(
    XAmzTargetDescribeServiceLifecycle.AWS_HEALTH_20160804_DESCRIBE_SERVICE_LIFECYCLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServiceLifecycleErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_service_lifecycle(
    XAmzTargetDescribeServiceLifecycle.AWS_HEALTH_20160804_DESCRIBE_SERVICE_LIFECYCLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServiceLifecycleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeServiceLifecycleOrStr](amazon_health_dashboard/models/enums/x_amz_target_describe_service_lifecycle.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_health_dashboard/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_health_dashboard/core/results.py)&#91;None, [DescribeServiceLifecycleErrorBody](amazon_health_dashboard/errors/describe_service_lifecycle_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeServiceLifecycleErrorBody](amazon_health_dashboard/errors/describe_service_lifecycle_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_health_dashboard/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

