<!-- Generated file — do not edit; regenerated with the SDK. -->

# GlobalNetworks — operations

Accessor: `client.global_networks` · Source: `amazon_cloud_wan/apis/global_networks.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.global_networks.create_global_network

- **Route**: `POST /global-networks`
- **Auth**: `sigv4`
- **Signature**: `def create_global_network(*, body: GlobalNetworksRequest | GlobalNetworksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateGlobalNetworkResponse`
- **Returns (raw)**: `ApiResult[CreateGlobalNetworkResponse, CreateGlobalNetworkErrorBody]`
- **Error**: `CreateGlobalNetworkErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksRequest` | `amazon_cloud_wan/models/global_networks_request.py` |
| `GlobalNetworksRequestDict` | `amazon_cloud_wan/models/global_networks_request.py` |
| `CreateGlobalNetworkResponse` | `amazon_cloud_wan/models/create_global_network_response.py` |
| `CreateGlobalNetworkErrorBody` | `amazon_cloud_wan/errors/create_global_network_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.global_networks.delete_global_network

- **Route**: `DELETE /global-networks/{GlobalNetworkId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_global_network(global_network_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId`
- **Returns (parsed)**: `DeleteGlobalNetworkResponse`
- **Returns (raw)**: `ApiResult[DeleteGlobalNetworkResponse, DeleteGlobalNetworkErrorBody]`
- **Error**: `DeleteGlobalNetworkErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteGlobalNetworkResponse` | `amazon_cloud_wan/models/delete_global_network_response.py` |
| `DeleteGlobalNetworkErrorBody` | `amazon_cloud_wan/errors/delete_global_network_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.global_networks.describe_global_networks

- **Route**: `GET /global-networks`
- **Auth**: `sigv4`
- **Signature**: `def describe_global_networks(*, global_network_ids: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `global_network_ids` — query `globalNetworkIds` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `DescribeGlobalNetworksResponse`
- **Returns (raw)**: `ApiResult[DescribeGlobalNetworksResponse, DescribeGlobalNetworksErrorBody]`
- **Error**: `DescribeGlobalNetworksErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeGlobalNetworksResponse` | `amazon_cloud_wan/models/describe_global_networks_response.py` |
| `DescribeGlobalNetworksErrorBody` | `amazon_cloud_wan/errors/describe_global_networks_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.global_networks.update_global_network

- **Route**: `PATCH /global-networks/{GlobalNetworkId}`
- **Auth**: `sigv4`
- **Signature**: `def update_global_network(global_network_id: str, *, body: GlobalNetworksRequestUpdateGlobalNetwork | GlobalNetworksRequestUpdateGlobalNetworkDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `body` — JSON body
- **Returns (parsed)**: `UpdateGlobalNetworkResponse`
- **Returns (raw)**: `ApiResult[UpdateGlobalNetworkResponse, UpdateGlobalNetworkErrorBody]`
- **Error**: `UpdateGlobalNetworkErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksRequestUpdateGlobalNetwork` | `amazon_cloud_wan/models/global_networks_request_update_global_network.py` |
| `GlobalNetworksRequestUpdateGlobalNetworkDict` | `amazon_cloud_wan/models/global_networks_request_update_global_network.py` |
| `UpdateGlobalNetworkResponse` | `amazon_cloud_wan/models/update_global_network_response.py` |
| `UpdateGlobalNetworkErrorBody` | `amazon_cloud_wan/errors/update_global_network_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

