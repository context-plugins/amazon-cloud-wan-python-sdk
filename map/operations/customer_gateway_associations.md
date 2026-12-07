<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomerGatewayAssociations — operations

Accessor: `client.customer_gateway_associations` · Source: `amazon_cloud_wan/apis/customer_gateway_associations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.customer_gateway_associations.associate_customer_gateway

- **Route**: `POST /global-networks/{GlobalNetworkId}/customer-gateway-associations`
- **Auth**: `sigv4`
- **Signature**: `def associate_customer_gateway(global_network_id: str, *, body: GlobalNetworksCustomerGatewayAssociationsRequest | GlobalNetworksCustomerGatewayAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `body` — JSON body
- **Returns (parsed)**: `AssociateCustomerGatewayResponse`
- **Returns (raw)**: `ApiResult[AssociateCustomerGatewayResponse, AssociateCustomerGatewayErrorBody]`
- **Error**: `AssociateCustomerGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksCustomerGatewayAssociationsRequest` | `amazon_cloud_wan/models/global_networks_customer_gateway_associations_request.py` |
| `GlobalNetworksCustomerGatewayAssociationsRequestDict` | `amazon_cloud_wan/models/global_networks_customer_gateway_associations_request.py` |
| `AssociateCustomerGatewayResponse` | `amazon_cloud_wan/models/associate_customer_gateway_response.py` |
| `AssociateCustomerGatewayErrorBody` | `amazon_cloud_wan/errors/associate_customer_gateway_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.customer_gateway_associations.disassociate_customer_gateway

- **Route**: `DELETE /global-networks/{GlobalNetworkId}/customer-gateway-associations/{CustomerGatewayArn}`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_customer_gateway(global_network_id: str, customer_gateway_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`, `customer_gateway_arn`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `customer_gateway_arn` — path `CustomerGatewayArn`
- **Returns (parsed)**: `DisassociateCustomerGatewayResponse`
- **Returns (raw)**: `ApiResult[DisassociateCustomerGatewayResponse, DisassociateCustomerGatewayErrorBody]`
- **Error**: `DisassociateCustomerGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateCustomerGatewayResponse` | `amazon_cloud_wan/models/disassociate_customer_gateway_response.py` |
| `DisassociateCustomerGatewayErrorBody` | `amazon_cloud_wan/errors/disassociate_customer_gateway_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.customer_gateway_associations.get_customer_gateway_associations

- **Route**: `GET /global-networks/{GlobalNetworkId}/customer-gateway-associations`
- **Auth**: `sigv4`
- **Signature**: `def get_customer_gateway_associations(global_network_id: str, *, customer_gateway_arns: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `customer_gateway_arns` — query `customerGatewayArns` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetCustomerGatewayAssociationsResponse`
- **Returns (raw)**: `ApiResult[GetCustomerGatewayAssociationsResponse, GetCustomerGatewayAssociationsErrorBody]`
- **Error**: `GetCustomerGatewayAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCustomerGatewayAssociationsResponse` | `amazon_cloud_wan/models/get_customer_gateway_associations_response.py` |
| `GetCustomerGatewayAssociationsErrorBody` | `amazon_cloud_wan/errors/get_customer_gateway_associations_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

