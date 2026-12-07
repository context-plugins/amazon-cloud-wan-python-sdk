<!-- Generated file — do not edit; regenerated with the SDK. -->

# ConnectPeers — operations

Accessor: `client.connect_peers` · Source: `amazon_cloud_wan/apis/connect_peers.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.connect_peers.create_connect_peer

- **Route**: `POST /connect-peers`
- **Auth**: `sigv4`
- **Signature**: `def create_connect_peer(*, body: ConnectPeersRequest | ConnectPeersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateConnectPeerResponse`
- **Returns (raw)**: `ApiResult[CreateConnectPeerResponse, CreateConnectPeerErrorBody]`
- **Error**: `CreateConnectPeerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectPeersRequest` | `amazon_cloud_wan/models/connect_peers_request.py` |
| `ConnectPeersRequestDict` | `amazon_cloud_wan/models/connect_peers_request.py` |
| `CreateConnectPeerResponse` | `amazon_cloud_wan/models/create_connect_peer_response.py` |
| `CreateConnectPeerErrorBody` | `amazon_cloud_wan/errors/create_connect_peer_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.connect_peers.delete_connect_peer

- **Route**: `DELETE /connect-peers/{ConnectPeerId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_connect_peer(connect_peer_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_peer_id`
- **Params**: `connect_peer_id` — path `ConnectPeerId`
- **Returns (parsed)**: `DeleteConnectPeerResponse`
- **Returns (raw)**: `ApiResult[DeleteConnectPeerResponse, DeleteConnectPeerErrorBody]`
- **Error**: `DeleteConnectPeerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteConnectPeerResponse` | `amazon_cloud_wan/models/delete_connect_peer_response.py` |
| `DeleteConnectPeerErrorBody` | `amazon_cloud_wan/errors/delete_connect_peer_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.connect_peers.get_connect_peer

- **Route**: `GET /connect-peers/{ConnectPeerId}`
- **Auth**: `sigv4`
- **Signature**: `def get_connect_peer(connect_peer_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_peer_id`
- **Params**: `connect_peer_id` — path `ConnectPeerId`
- **Returns (parsed)**: `GetConnectPeerResponse`
- **Returns (raw)**: `ApiResult[GetConnectPeerResponse, GetConnectPeerErrorBody]`
- **Error**: `GetConnectPeerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConnectPeerResponse` | `amazon_cloud_wan/models/get_connect_peer_response.py` |
| `GetConnectPeerErrorBody` | `amazon_cloud_wan/errors/get_connect_peer_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.connect_peers.list_connect_peers

- **Route**: `GET /connect-peers`
- **Auth**: `sigv4`
- **Signature**: `def list_connect_peers(*, core_network_id: str | None = None, connect_attachment_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `core_network_id` — query `coreNetworkId` · `connect_attachment_id` — query `connectAttachmentId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListConnectPeersResponse`
- **Returns (raw)**: `ApiResult[ListConnectPeersResponse, ListConnectPeersErrorBody]`
- **Error**: `ListConnectPeersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListConnectPeersResponse` | `amazon_cloud_wan/models/list_connect_peers_response.py` |
| `ListConnectPeersErrorBody` | `amazon_cloud_wan/errors/list_connect_peers_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

