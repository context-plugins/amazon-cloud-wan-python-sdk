<!-- Generated file — do not edit; regenerated with the SDK. -->

# CoreNetworks — operations

Accessor: `client.core_networks` · Source: `amazon_cloud_wan/apis/core_networks.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.core_networks.create_core_network

- **Route**: `POST /core-networks`
- **Auth**: `sigv4`
- **Signature**: `def create_core_network(*, body: CoreNetworksRequest | CoreNetworksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateCoreNetworkResponse`
- **Returns (raw)**: `ApiResult[CreateCoreNetworkResponse, CreateCoreNetworkErrorBody]`
- **Error**: `CreateCoreNetworkErrorBody` — **Case A (typed)**
- **Error arms**: `CoreNetworkPolicyException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CoreNetworksRequest` | `amazon_cloud_wan/models/core_networks_request.py` |
| `CoreNetworksRequestDict` | `amazon_cloud_wan/models/core_networks_request.py` |
| `CreateCoreNetworkResponse` | `amazon_cloud_wan/models/create_core_network_response.py` |
| `CreateCoreNetworkErrorBody` | `amazon_cloud_wan/errors/create_core_network_error.py` |
| `CoreNetworkPolicyException` | `amazon_cloud_wan/models/core_network_policy_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.core_networks.delete_core_network

- **Route**: `DELETE /core-networks/{CoreNetworkId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_core_network(core_network_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`
- **Params**: `core_network_id` — path `CoreNetworkId`
- **Returns (parsed)**: `DeleteCoreNetworkResponse`
- **Returns (raw)**: `ApiResult[DeleteCoreNetworkResponse, DeleteCoreNetworkErrorBody]`
- **Error**: `DeleteCoreNetworkErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCoreNetworkResponse` | `amazon_cloud_wan/models/delete_core_network_response.py` |
| `DeleteCoreNetworkErrorBody` | `amazon_cloud_wan/errors/delete_core_network_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.core_networks.delete_core_network_prefix_list_association

- **Route**: `DELETE /prefix-list/{PrefixListArn}/core-network/{CoreNetworkId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_core_network_prefix_list_association(core_network_id: str, prefix_list_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`, `prefix_list_arn`
- **Params**: `core_network_id` — path `CoreNetworkId` · `prefix_list_arn` — path `PrefixListArn`
- **Returns (parsed)**: `DeleteCoreNetworkPrefixListAssociationResponse`
- **Returns (raw)**: `ApiResult[DeleteCoreNetworkPrefixListAssociationResponse, DeleteCoreNetworkPrefixListAssociationErrorBody]`
- **Error**: `DeleteCoreNetworkPrefixListAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCoreNetworkPrefixListAssociationResponse` | `amazon_cloud_wan/models/delete_core_network_prefix_list_association_response.py` |
| `DeleteCoreNetworkPrefixListAssociationErrorBody` | `amazon_cloud_wan/errors/delete_core_network_prefix_list_association_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.core_networks.get_core_network

- **Route**: `GET /core-networks/{CoreNetworkId}`
- **Auth**: `sigv4`
- **Signature**: `def get_core_network(core_network_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`
- **Params**: `core_network_id` — path `CoreNetworkId`
- **Returns (parsed)**: `GetCoreNetworkResponse`
- **Returns (raw)**: `ApiResult[GetCoreNetworkResponse, GetCoreNetworkErrorBody]`
- **Error**: `GetCoreNetworkErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCoreNetworkResponse` | `amazon_cloud_wan/models/get_core_network_response.py` |
| `GetCoreNetworkErrorBody` | `amazon_cloud_wan/errors/get_core_network_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.core_networks.list_core_networks

- **Route**: `GET /core-networks`
- **Auth**: `sigv4`
- **Signature**: `def list_core_networks(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListCoreNetworksResponse`
- **Returns (raw)**: `ApiResult[ListCoreNetworksResponse, ListCoreNetworksErrorBody]`
- **Error**: `ListCoreNetworksErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCoreNetworksResponse` | `amazon_cloud_wan/models/list_core_networks_response.py` |
| `ListCoreNetworksErrorBody` | `amazon_cloud_wan/errors/list_core_networks_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.core_networks.update_core_network

- **Route**: `PATCH /core-networks/{CoreNetworkId}`
- **Auth**: `sigv4`
- **Signature**: `def update_core_network(core_network_id: str, *, body: CoreNetworksRequestUpdateCoreNetwork | CoreNetworksRequestUpdateCoreNetworkDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`
- **Params**: `core_network_id` — path `CoreNetworkId` · `body` — JSON body
- **Returns (parsed)**: `UpdateCoreNetworkResponse`
- **Returns (raw)**: `ApiResult[UpdateCoreNetworkResponse, UpdateCoreNetworkErrorBody]`
- **Error**: `UpdateCoreNetworkErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CoreNetworksRequestUpdateCoreNetwork` | `amazon_cloud_wan/models/core_networks_request_update_core_network.py` |
| `CoreNetworksRequestUpdateCoreNetworkDict` | `amazon_cloud_wan/models/core_networks_request_update_core_network.py` |
| `UpdateCoreNetworkResponse` | `amazon_cloud_wan/models/update_core_network_response.py` |
| `UpdateCoreNetworkErrorBody` | `amazon_cloud_wan/errors/update_core_network_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

