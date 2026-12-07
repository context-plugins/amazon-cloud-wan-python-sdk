<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayRegistrations — operations

Accessor: `client.transit_gateway_registrations` · Source: `amazon_cloud_wan/apis/transit_gateway_registrations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_registrations.deregister_transit_gateway

- **Route**: `DELETE /global-networks/{GlobalNetworkId}/transit-gateway-registrations/{TransitGatewayArn}`
- **Auth**: `sigv4`
- **Signature**: `def deregister_transit_gateway(global_network_id: str, transit_gateway_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`, `transit_gateway_arn`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `transit_gateway_arn` — path `TransitGatewayArn`
- **Returns (parsed)**: `DeregisterTransitGatewayResponse`
- **Returns (raw)**: `ApiResult[DeregisterTransitGatewayResponse, DeregisterTransitGatewayErrorBody]`
- **Error**: `DeregisterTransitGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeregisterTransitGatewayResponse` | `amazon_cloud_wan/models/deregister_transit_gateway_response.py` |
| `DeregisterTransitGatewayErrorBody` | `amazon_cloud_wan/errors/deregister_transit_gateway_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.transit_gateway_registrations.get_transit_gateway_registrations

- **Route**: `GET /global-networks/{GlobalNetworkId}/transit-gateway-registrations`
- **Auth**: `sigv4`
- **Signature**: `def get_transit_gateway_registrations(global_network_id: str, *, transit_gateway_arns: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `transit_gateway_arns` — query `transitGatewayArns` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetTransitGatewayRegistrationsResponse`
- **Returns (raw)**: `ApiResult[GetTransitGatewayRegistrationsResponse, GetTransitGatewayRegistrationsErrorBody]`
- **Error**: `GetTransitGatewayRegistrationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTransitGatewayRegistrationsResponse` | `amazon_cloud_wan/models/get_transit_gateway_registrations_response.py` |
| `GetTransitGatewayRegistrationsErrorBody` | `amazon_cloud_wan/errors/get_transit_gateway_registrations_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.transit_gateway_registrations.register_transit_gateway

- **Route**: `POST /global-networks/{GlobalNetworkId}/transit-gateway-registrations`
- **Auth**: `sigv4`
- **Signature**: `def register_transit_gateway(global_network_id: str, *, body: GlobalNetworksTransitGatewayRegistrationsRequest | GlobalNetworksTransitGatewayRegistrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `body` — JSON body
- **Returns (parsed)**: `RegisterTransitGatewayResponse`
- **Returns (raw)**: `ApiResult[RegisterTransitGatewayResponse, RegisterTransitGatewayErrorBody]`
- **Error**: `RegisterTransitGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksTransitGatewayRegistrationsRequest` | `amazon_cloud_wan/models/global_networks_transit_gateway_registrations_request.py` |
| `GlobalNetworksTransitGatewayRegistrationsRequestDict` | `amazon_cloud_wan/models/global_networks_transit_gateway_registrations_request.py` |
| `RegisterTransitGatewayResponse` | `amazon_cloud_wan/models/register_transit_gateway_response.py` |
| `RegisterTransitGatewayErrorBody` | `amazon_cloud_wan/errors/register_transit_gateway_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

