<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayConnectPeerAssociations — operations

Accessor: `client.transit_gateway_connect_peer_associations` · Source: `amazon_cloud_wan/apis/transit_gateway_connect_peer_associations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_connect_peer_associations.associate_transit_gateway_connect_peer

- **Route**: `POST /global-networks/{GlobalNetworkId}/transit-gateway-connect-peer-associations`
- **Auth**: `sigv4`
- **Signature**: `def associate_transit_gateway_connect_peer(global_network_id: str, *, body: GlobalNetworksTransitGatewayConnectPeerAssociationsRequest | GlobalNetworksTransitGatewayConnectPeerAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `body` — JSON body
- **Returns (parsed)**: `AssociateTransitGatewayConnectPeerResponse`
- **Returns (raw)**: `ApiResult[AssociateTransitGatewayConnectPeerResponse, AssociateTransitGatewayConnectPeerErrorBody]`
- **Error**: `AssociateTransitGatewayConnectPeerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksTransitGatewayConnectPeerAssociationsRequest` | `amazon_cloud_wan/models/global_networks_transit_gateway_connect_peer_associations_request.py` |
| `GlobalNetworksTransitGatewayConnectPeerAssociationsRequestDict` | `amazon_cloud_wan/models/global_networks_transit_gateway_connect_peer_associations_request.py` |
| `AssociateTransitGatewayConnectPeerResponse` | `amazon_cloud_wan/models/associate_transit_gateway_connect_peer_response.py` |
| `AssociateTransitGatewayConnectPeerErrorBody` | `amazon_cloud_wan/errors/associate_transit_gateway_connect_peer_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.transit_gateway_connect_peer_associations.disassociate_transit_gateway_connect_peer

- **Route**: `DELETE /global-networks/{GlobalNetworkId}/transit-gateway-connect-peer-associations/{TransitGatewayConnectPeerArn}`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_transit_gateway_connect_peer(global_network_id: str, transit_gateway_connect_peer_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`, `transit_gateway_connect_peer_arn`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `transit_gateway_connect_peer_arn` — path `TransitGatewayConnectPeerArn`
- **Returns (parsed)**: `DisassociateTransitGatewayConnectPeerResponse`
- **Returns (raw)**: `ApiResult[DisassociateTransitGatewayConnectPeerResponse, DisassociateTransitGatewayConnectPeerErrorBody]`
- **Error**: `DisassociateTransitGatewayConnectPeerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateTransitGatewayConnectPeerResponse` | `amazon_cloud_wan/models/disassociate_transit_gateway_connect_peer_response.py` |
| `DisassociateTransitGatewayConnectPeerErrorBody` | `amazon_cloud_wan/errors/disassociate_transit_gateway_connect_peer_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.transit_gateway_connect_peer_associations.get_transit_gateway_connect_peer_associations

- **Route**: `GET /global-networks/{GlobalNetworkId}/transit-gateway-connect-peer-associations`
- **Auth**: `sigv4`
- **Signature**: `def get_transit_gateway_connect_peer_associations(global_network_id: str, *, transit_gateway_connect_peer_arns: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `transit_gateway_connect_peer_arns` — query `transitGatewayConnectPeerArns` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetTransitGatewayConnectPeerAssociationsResponse`
- **Returns (raw)**: `ApiResult[GetTransitGatewayConnectPeerAssociationsResponse, GetTransitGatewayConnectPeerAssociationsErrorBody]`
- **Error**: `GetTransitGatewayConnectPeerAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTransitGatewayConnectPeerAssociationsResponse` | `amazon_cloud_wan/models/get_transit_gateway_connect_peer_associations_response.py` |
| `GetTransitGatewayConnectPeerAssociationsErrorBody` | `amazon_cloud_wan/errors/get_transit_gateway_connect_peer_associations_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

