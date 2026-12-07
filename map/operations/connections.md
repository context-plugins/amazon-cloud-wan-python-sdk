<!-- Generated file — do not edit; regenerated with the SDK. -->

# Connections — operations

Accessor: `client.connections` · Source: `amazon_cloud_wan/apis/connections.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.connections.create_connection

- **Route**: `POST /global-networks/{GlobalNetworkId}/connections`
- **Auth**: `sigv4`
- **Signature**: `def create_connection(global_network_id: str, *, body: GlobalNetworksConnectionsRequest | GlobalNetworksConnectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `body` — JSON body
- **Returns (parsed)**: `CreateConnectionResponse`
- **Returns (raw)**: `ApiResult[CreateConnectionResponse, CreateConnectionErrorBody]`
- **Error**: `CreateConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksConnectionsRequest` | `amazon_cloud_wan/models/global_networks_connections_request.py` |
| `GlobalNetworksConnectionsRequestDict` | `amazon_cloud_wan/models/global_networks_connections_request.py` |
| `CreateConnectionResponse` | `amazon_cloud_wan/models/create_connection_response.py` |
| `CreateConnectionErrorBody` | `amazon_cloud_wan/errors/create_connection_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.connections.delete_connection

- **Route**: `DELETE /global-networks/{GlobalNetworkId}/connections/{ConnectionId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_connection(global_network_id: str, connection_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`, `connection_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `connection_id` — path `ConnectionId`
- **Returns (parsed)**: `DeleteConnectionResponse`
- **Returns (raw)**: `ApiResult[DeleteConnectionResponse, DeleteConnectionErrorBody]`
- **Error**: `DeleteConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteConnectionResponse` | `amazon_cloud_wan/models/delete_connection_response.py` |
| `DeleteConnectionErrorBody` | `amazon_cloud_wan/errors/delete_connection_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.connections.get_connections

- **Route**: `GET /global-networks/{GlobalNetworkId}/connections`
- **Auth**: `sigv4`
- **Signature**: `def get_connections(global_network_id: str, *, connection_ids: list[str] | None = None, device_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `connection_ids` — query `connectionIds` · `device_id` — query `deviceId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetConnectionsResponse`
- **Returns (raw)**: `ApiResult[GetConnectionsResponse, GetConnectionsErrorBody]`
- **Error**: `GetConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConnectionsResponse` | `amazon_cloud_wan/models/get_connections_response.py` |
| `GetConnectionsErrorBody` | `amazon_cloud_wan/errors/get_connections_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.connections.update_connection

- **Route**: `PATCH /global-networks/{GlobalNetworkId}/connections/{ConnectionId}`
- **Auth**: `sigv4`
- **Signature**: `def update_connection(global_network_id: str, connection_id: str, *, body: GlobalNetworksConnectionsRequestUpdateConnection | GlobalNetworksConnectionsRequestUpdateConnectionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`, `connection_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `connection_id` — path `ConnectionId` · `body` — JSON body
- **Returns (parsed)**: `UpdateConnectionResponse`
- **Returns (raw)**: `ApiResult[UpdateConnectionResponse, UpdateConnectionErrorBody]`
- **Error**: `UpdateConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksConnectionsRequestUpdateConnection` | `amazon_cloud_wan/models/global_networks_connections_request_update_connection.py` |
| `GlobalNetworksConnectionsRequestUpdateConnectionDict` | `amazon_cloud_wan/models/global_networks_connections_request_update_connection.py` |
| `UpdateConnectionResponse` | `amazon_cloud_wan/models/update_connection_response.py` |
| `UpdateConnectionErrorBody` | `amazon_cloud_wan/errors/update_connection_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

