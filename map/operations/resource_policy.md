<!-- Generated file — do not edit; regenerated with the SDK. -->

# ResourcePolicy — operations

Accessor: `client.resource_policy` · Source: `amazon_cloud_wan/apis/resource_policy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.resource_policy.delete_resource_policy

- **Route**: `DELETE /resource-policy/{ResourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def delete_resource_policy(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteResourcePolicyErrorBody]`
- **Error**: `DeleteResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteResourcePolicyErrorBody` | `amazon_cloud_wan/errors/delete_resource_policy_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.resource_policy.get_resource_policy

- **Route**: `GET /resource-policy/{ResourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def get_resource_policy(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn`
- **Returns (parsed)**: `GetResourcePolicyResponse`
- **Returns (raw)**: `ApiResult[GetResourcePolicyResponse, GetResourcePolicyErrorBody]`
- **Error**: `GetResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetResourcePolicyResponse` | `amazon_cloud_wan/models/get_resource_policy_response.py` |
| `GetResourcePolicyErrorBody` | `amazon_cloud_wan/errors/get_resource_policy_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.resource_policy.put_resource_policy

- **Route**: `POST /resource-policy/{ResourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def put_resource_policy(resource_arn: str, *, body: ResourcePolicyRequest | ResourcePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutResourcePolicyErrorBody]`
- **Error**: `PutResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourcePolicyRequest` | `amazon_cloud_wan/models/resource_policy_request.py` |
| `ResourcePolicyRequestDict` | `amazon_cloud_wan/models/resource_policy_request.py` |
| `PutResourcePolicyErrorBody` | `amazon_cloud_wan/errors/put_resource_policy_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

