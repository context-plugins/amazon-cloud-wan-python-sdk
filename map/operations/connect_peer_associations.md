<!-- Generated file — do not edit; regenerated with the SDK. -->

# ConnectPeerAssociations — operations

Accessor: `client.connect_peer_associations` · Source: `amazon_cloud_wan/apis/connect_peer_associations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.connect_peer_associations.associate_connect_peer

- **Route**: `POST /global-networks/{GlobalNetworkId}/connect-peer-associations`
- **Auth**: `sigv4`
- **Signature**: `def associate_connect_peer(global_network_id: str, *, body: GlobalNetworksConnectPeerAssociationsRequest | GlobalNetworksConnectPeerAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `body` — JSON body
- **Returns (parsed)**: `AssociateConnectPeerResponse`
- **Returns (raw)**: `ApiResult[AssociateConnectPeerResponse, AssociateConnectPeerErrorBody]`
- **Error**: `AssociateConnectPeerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksConnectPeerAssociationsRequest` | `amazon_cloud_wan/models/global_networks_connect_peer_associations_request.py` |
| `GlobalNetworksConnectPeerAssociationsRequestDict` | `amazon_cloud_wan/models/global_networks_connect_peer_associations_request.py` |
| `AssociateConnectPeerResponse` | `amazon_cloud_wan/models/associate_connect_peer_response.py` |
| `AssociateConnectPeerErrorBody` | `amazon_cloud_wan/errors/associate_connect_peer_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.connect_peer_associations.disassociate_connect_peer

- **Route**: `DELETE /global-networks/{GlobalNetworkId}/connect-peer-associations/{ConnectPeerId}`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_connect_peer(global_network_id: str, connect_peer_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`, `connect_peer_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `connect_peer_id` — path `ConnectPeerId`
- **Returns (parsed)**: `DisassociateConnectPeerResponse`
- **Returns (raw)**: `ApiResult[DisassociateConnectPeerResponse, DisassociateConnectPeerErrorBody]`
- **Error**: `DisassociateConnectPeerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateConnectPeerResponse` | `amazon_cloud_wan/models/disassociate_connect_peer_response.py` |
| `DisassociateConnectPeerErrorBody` | `amazon_cloud_wan/errors/disassociate_connect_peer_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.connect_peer_associations.get_connect_peer_associations

- **Route**: `GET /global-networks/{GlobalNetworkId}/connect-peer-associations`
- **Auth**: `sigv4`
- **Signature**: `def get_connect_peer_associations(global_network_id: str, *, connect_peer_ids: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `connect_peer_ids` — query `connectPeerIds` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetConnectPeerAssociationsResponse`
- **Returns (raw)**: `ApiResult[GetConnectPeerAssociationsResponse, GetConnectPeerAssociationsErrorBody]`
- **Error**: `GetConnectPeerAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConnectPeerAssociationsResponse` | `amazon_cloud_wan/models/get_connect_peer_associations_response.py` |
| `GetConnectPeerAssociationsErrorBody` | `amazon_cloud_wan/errors/get_connect_peer_associations_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

