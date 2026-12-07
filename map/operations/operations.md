<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_cloud_wan/apis/operations.py` · 40 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.accept_attachment

- **Route**: `POST /attachments/{AttachmentId}/accept`
- **Auth**: `sigv4`
- **Signature**: `def accept_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `attachment_id`
- **Params**: `attachment_id` — path `AttachmentId`
- **Returns (parsed)**: `AcceptAttachmentResponse`
- **Returns (raw)**: `ApiResult[AcceptAttachmentResponse, AcceptAttachmentErrorBody]`
- **Error**: `AcceptAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AcceptAttachmentResponse` | `amazon_cloud_wan/models/accept_attachment_response.py` |
| `AcceptAttachmentErrorBody` | `amazon_cloud_wan/errors/accept_attachment_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.create_connect_attachment

- **Route**: `POST /connect-attachments`
- **Auth**: `sigv4`
- **Signature**: `def create_connect_attachment(*, body: ConnectAttachmentsRequest | ConnectAttachmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateConnectAttachmentResponse`
- **Returns (raw)**: `ApiResult[CreateConnectAttachmentResponse, CreateConnectAttachmentErrorBody]`
- **Error**: `CreateConnectAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectAttachmentsRequest` | `amazon_cloud_wan/models/connect_attachments_request.py` |
| `ConnectAttachmentsRequestDict` | `amazon_cloud_wan/models/connect_attachments_request.py` |
| `CreateConnectAttachmentResponse` | `amazon_cloud_wan/models/create_connect_attachment_response.py` |
| `CreateConnectAttachmentErrorBody` | `amazon_cloud_wan/errors/create_connect_attachment_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.create_core_network_prefix_list_association

- **Route**: `POST /prefix-list`
- **Auth**: `sigv4`
- **Signature**: `def create_core_network_prefix_list_association(*, body: PrefixListRequest | PrefixListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateCoreNetworkPrefixListAssociationResponse`
- **Returns (raw)**: `ApiResult[CreateCoreNetworkPrefixListAssociationResponse, CreateCoreNetworkPrefixListAssociationErrorBody]`
- **Error**: `CreateCoreNetworkPrefixListAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PrefixListRequest` | `amazon_cloud_wan/models/prefix_list_request.py` |
| `PrefixListRequestDict` | `amazon_cloud_wan/models/prefix_list_request.py` |
| `CreateCoreNetworkPrefixListAssociationResponse` | `amazon_cloud_wan/models/create_core_network_prefix_list_association_response.py` |
| `CreateCoreNetworkPrefixListAssociationErrorBody` | `amazon_cloud_wan/errors/create_core_network_prefix_list_association_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.create_site_to_site_vpn_attachment

- **Route**: `POST /site-to-site-vpn-attachments`
- **Auth**: `sigv4`
- **Signature**: `def create_site_to_site_vpn_attachment(*, body: SiteToSiteVpnAttachmentsRequest | SiteToSiteVpnAttachmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateSiteToSiteVpnAttachmentResponse`
- **Returns (raw)**: `ApiResult[CreateSiteToSiteVpnAttachmentResponse, CreateSiteToSiteVpnAttachmentErrorBody]`
- **Error**: `CreateSiteToSiteVpnAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SiteToSiteVpnAttachmentsRequest` | `amazon_cloud_wan/models/site_to_site_vpn_attachments_request.py` |
| `SiteToSiteVpnAttachmentsRequestDict` | `amazon_cloud_wan/models/site_to_site_vpn_attachments_request.py` |
| `CreateSiteToSiteVpnAttachmentResponse` | `amazon_cloud_wan/models/create_site_to_site_vpn_attachment_response.py` |
| `CreateSiteToSiteVpnAttachmentErrorBody` | `amazon_cloud_wan/errors/create_site_to_site_vpn_attachment_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.create_transit_gateway_peering

- **Route**: `POST /transit-gateway-peerings`
- **Auth**: `sigv4`
- **Signature**: `def create_transit_gateway_peering(*, body: TransitGatewayPeeringsRequest | TransitGatewayPeeringsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateTransitGatewayPeeringResponse`
- **Returns (raw)**: `ApiResult[CreateTransitGatewayPeeringResponse, CreateTransitGatewayPeeringErrorBody]`
- **Error**: `CreateTransitGatewayPeeringErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TransitGatewayPeeringsRequest` | `amazon_cloud_wan/models/transit_gateway_peerings_request.py` |
| `TransitGatewayPeeringsRequestDict` | `amazon_cloud_wan/models/transit_gateway_peerings_request.py` |
| `CreateTransitGatewayPeeringResponse` | `amazon_cloud_wan/models/create_transit_gateway_peering_response.py` |
| `CreateTransitGatewayPeeringErrorBody` | `amazon_cloud_wan/errors/create_transit_gateway_peering_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.create_transit_gateway_route_table_attachment

- **Route**: `POST /transit-gateway-route-table-attachments`
- **Auth**: `sigv4`
- **Signature**: `def create_transit_gateway_route_table_attachment(*, body: TransitGatewayRouteTableAttachmentsRequest | TransitGatewayRouteTableAttachmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateTransitGatewayRouteTableAttachmentResponse`
- **Returns (raw)**: `ApiResult[CreateTransitGatewayRouteTableAttachmentResponse, CreateTransitGatewayRouteTableAttachmentErrorBody]`
- **Error**: `CreateTransitGatewayRouteTableAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TransitGatewayRouteTableAttachmentsRequest` | `amazon_cloud_wan/models/transit_gateway_route_table_attachments_request.py` |
| `TransitGatewayRouteTableAttachmentsRequestDict` | `amazon_cloud_wan/models/transit_gateway_route_table_attachments_request.py` |
| `CreateTransitGatewayRouteTableAttachmentResponse` | `amazon_cloud_wan/models/create_transit_gateway_route_table_attachment_response.py` |
| `CreateTransitGatewayRouteTableAttachmentErrorBody` | `amazon_cloud_wan/errors/create_transit_gateway_route_table_attachment_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.delete_attachment

- **Route**: `DELETE /attachments/{AttachmentId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `attachment_id`
- **Params**: `attachment_id` — path `AttachmentId`
- **Returns (parsed)**: `DeleteAttachmentResponse`
- **Returns (raw)**: `ApiResult[DeleteAttachmentResponse, DeleteAttachmentErrorBody]`
- **Error**: `DeleteAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAttachmentResponse` | `amazon_cloud_wan/models/delete_attachment_response.py` |
| `DeleteAttachmentErrorBody` | `amazon_cloud_wan/errors/delete_attachment_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.delete_core_network_policy_version

- **Route**: `DELETE /core-networks/{CoreNetworkId}/core-network-policy-versions/{PolicyVersionId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_core_network_policy_version(core_network_id: str, policy_version_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`, `policy_version_id`
- **Params**: `core_network_id` — path `CoreNetworkId` · `policy_version_id` — path `PolicyVersionId`
- **Returns (parsed)**: `DeleteCoreNetworkPolicyVersionResponse`
- **Returns (raw)**: `ApiResult[DeleteCoreNetworkPolicyVersionResponse, DeleteCoreNetworkPolicyVersionErrorBody]`
- **Error**: `DeleteCoreNetworkPolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCoreNetworkPolicyVersionResponse` | `amazon_cloud_wan/models/delete_core_network_policy_version_response.py` |
| `DeleteCoreNetworkPolicyVersionErrorBody` | `amazon_cloud_wan/errors/delete_core_network_policy_version_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.delete_peering

- **Route**: `DELETE /peerings/{PeeringId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_peering(peering_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `peering_id`
- **Params**: `peering_id` — path `PeeringId`
- **Returns (parsed)**: `DeletePeeringResponse`
- **Returns (raw)**: `ApiResult[DeletePeeringResponse, DeletePeeringErrorBody]`
- **Error**: `DeletePeeringErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePeeringResponse` | `amazon_cloud_wan/models/delete_peering_response.py` |
| `DeletePeeringErrorBody` | `amazon_cloud_wan/errors/delete_peering_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.execute_core_network_change_set

- **Route**: `POST /core-networks/{CoreNetworkId}/core-network-change-sets/{PolicyVersionId}/execute`
- **Auth**: `sigv4`
- **Signature**: `def execute_core_network_change_set(core_network_id: str, policy_version_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`, `policy_version_id`
- **Params**: `core_network_id` — path `CoreNetworkId` · `policy_version_id` — path `PolicyVersionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ExecuteCoreNetworkChangeSetErrorBody]`
- **Error**: `ExecuteCoreNetworkChangeSetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExecuteCoreNetworkChangeSetErrorBody` | `amazon_cloud_wan/errors/execute_core_network_change_set_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.get_connect_attachment

- **Route**: `GET /connect-attachments/{AttachmentId}`
- **Auth**: `sigv4`
- **Signature**: `def get_connect_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `attachment_id`
- **Params**: `attachment_id` — path `AttachmentId`
- **Returns (parsed)**: `GetConnectAttachmentResponse`
- **Returns (raw)**: `ApiResult[GetConnectAttachmentResponse, GetConnectAttachmentErrorBody]`
- **Error**: `GetConnectAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConnectAttachmentResponse` | `amazon_cloud_wan/models/get_connect_attachment_response.py` |
| `GetConnectAttachmentErrorBody` | `amazon_cloud_wan/errors/get_connect_attachment_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.get_core_network_change_events

- **Route**: `GET /core-networks/{CoreNetworkId}/core-network-change-events/{PolicyVersionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_core_network_change_events(core_network_id: str, policy_version_id: int, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`, `policy_version_id`
- **Params**: `core_network_id` — path `CoreNetworkId` · `policy_version_id` — path `PolicyVersionId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetCoreNetworkChangeEventsResponse`
- **Returns (raw)**: `ApiResult[GetCoreNetworkChangeEventsResponse, GetCoreNetworkChangeEventsErrorBody]`
- **Error**: `GetCoreNetworkChangeEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCoreNetworkChangeEventsResponse` | `amazon_cloud_wan/models/get_core_network_change_events_response.py` |
| `GetCoreNetworkChangeEventsErrorBody` | `amazon_cloud_wan/errors/get_core_network_change_events_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.get_core_network_change_set

- **Route**: `GET /core-networks/{CoreNetworkId}/core-network-change-sets/{PolicyVersionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_core_network_change_set(core_network_id: str, policy_version_id: int, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`, `policy_version_id`
- **Params**: `core_network_id` — path `CoreNetworkId` · `policy_version_id` — path `PolicyVersionId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetCoreNetworkChangeSetResponse`
- **Returns (raw)**: `ApiResult[GetCoreNetworkChangeSetResponse, GetCoreNetworkChangeSetErrorBody]`
- **Error**: `GetCoreNetworkChangeSetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCoreNetworkChangeSetResponse` | `amazon_cloud_wan/models/get_core_network_change_set_response.py` |
| `GetCoreNetworkChangeSetErrorBody` | `amazon_cloud_wan/errors/get_core_network_change_set_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.get_core_network_policy

- **Route**: `GET /core-networks/{CoreNetworkId}/core-network-policy`
- **Auth**: `sigv4`
- **Signature**: `def get_core_network_policy(core_network_id: str, *, policy_version_id: int | None = None, alias: AliasGetCoreNetworkPolicyOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`
- **Params**: `core_network_id` — path `CoreNetworkId` · `policy_version_id` — query `policyVersionId` · `alias` — query
- **Returns (parsed)**: `GetCoreNetworkPolicyResponse`
- **Returns (raw)**: `ApiResult[GetCoreNetworkPolicyResponse, GetCoreNetworkPolicyErrorBody]`
- **Error**: `GetCoreNetworkPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AliasGetCoreNetworkPolicyOrStr` | `amazon_cloud_wan/models/enums/alias_get_core_network_policy.py` |
| `GetCoreNetworkPolicyResponse` | `amazon_cloud_wan/models/get_core_network_policy_response.py` |
| `GetCoreNetworkPolicyErrorBody` | `amazon_cloud_wan/errors/get_core_network_policy_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.get_network_resource_counts

- **Route**: `GET /global-networks/{GlobalNetworkId}/network-resource-count`
- **Auth**: `sigv4`
- **Signature**: `def get_network_resource_counts(global_network_id: str, *, resource_type: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `resource_type` — query `resourceType` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetNetworkResourceCountsResponse`
- **Returns (raw)**: `ApiResult[GetNetworkResourceCountsResponse, GetNetworkResourceCountsErrorBody]`
- **Error**: `GetNetworkResourceCountsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetNetworkResourceCountsResponse` | `amazon_cloud_wan/models/get_network_resource_counts_response.py` |
| `GetNetworkResourceCountsErrorBody` | `amazon_cloud_wan/errors/get_network_resource_counts_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.get_network_resource_relationships

- **Route**: `GET /global-networks/{GlobalNetworkId}/network-resource-relationships`
- **Auth**: `sigv4`
- **Signature**: `def get_network_resource_relationships(global_network_id: str, *, core_network_id: str | None = None, registered_gateway_arn: str | None = None, aws_region: str | None = None, account_id: str | None = None, resource_type: str | None = None, resource_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `core_network_id` — query `coreNetworkId` · `registered_gateway_arn` — query `registeredGatewayArn` · `aws_region` — query `awsRegion` · `account_id` — query `accountId` · `resource_type` — query `resourceType` · `resource_arn` — query `resourceArn` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetNetworkResourceRelationshipsResponse`
- **Returns (raw)**: `ApiResult[GetNetworkResourceRelationshipsResponse, GetNetworkResourceRelationshipsErrorBody]`
- **Error**: `GetNetworkResourceRelationshipsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetNetworkResourceRelationshipsResponse` | `amazon_cloud_wan/models/get_network_resource_relationships_response.py` |
| `GetNetworkResourceRelationshipsErrorBody` | `amazon_cloud_wan/errors/get_network_resource_relationships_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.get_network_resources

- **Route**: `GET /global-networks/{GlobalNetworkId}/network-resources`
- **Auth**: `sigv4`
- **Signature**: `def get_network_resources(global_network_id: str, *, core_network_id: str | None = None, registered_gateway_arn: str | None = None, aws_region: str | None = None, account_id: str | None = None, resource_type: str | None = None, resource_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `core_network_id` — query `coreNetworkId` · `registered_gateway_arn` — query `registeredGatewayArn` · `aws_region` — query `awsRegion` · `account_id` — query `accountId` · `resource_type` — query `resourceType` · `resource_arn` — query `resourceArn` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetNetworkResourcesResponse`
- **Returns (raw)**: `ApiResult[GetNetworkResourcesResponse, GetNetworkResourcesErrorBody]`
- **Error**: `GetNetworkResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetNetworkResourcesResponse` | `amazon_cloud_wan/models/get_network_resources_response.py` |
| `GetNetworkResourcesErrorBody` | `amazon_cloud_wan/errors/get_network_resources_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.get_network_routes

- **Route**: `POST /global-networks/{GlobalNetworkId}/network-routes`
- **Auth**: `sigv4`
- **Signature**: `def get_network_routes(global_network_id: str, *, body: GlobalNetworksNetworkRoutesRequest | GlobalNetworksNetworkRoutesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `body` — JSON body
- **Returns (parsed)**: `GetNetworkRoutesResponse`
- **Returns (raw)**: `ApiResult[GetNetworkRoutesResponse, GetNetworkRoutesErrorBody]`
- **Error**: `GetNetworkRoutesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksNetworkRoutesRequest` | `amazon_cloud_wan/models/global_networks_network_routes_request.py` |
| `GlobalNetworksNetworkRoutesRequestDict` | `amazon_cloud_wan/models/global_networks_network_routes_request.py` |
| `GetNetworkRoutesResponse` | `amazon_cloud_wan/models/get_network_routes_response.py` |
| `GetNetworkRoutesErrorBody` | `amazon_cloud_wan/errors/get_network_routes_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.get_network_telemetry

- **Route**: `GET /global-networks/{GlobalNetworkId}/network-telemetry`
- **Auth**: `sigv4`
- **Signature**: `def get_network_telemetry(global_network_id: str, *, core_network_id: str | None = None, registered_gateway_arn: str | None = None, aws_region: str | None = None, account_id: str | None = None, resource_type: str | None = None, resource_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `core_network_id` — query `coreNetworkId` · `registered_gateway_arn` — query `registeredGatewayArn` · `aws_region` — query `awsRegion` · `account_id` — query `accountId` · `resource_type` — query `resourceType` · `resource_arn` — query `resourceArn` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetNetworkTelemetryResponse`
- **Returns (raw)**: `ApiResult[GetNetworkTelemetryResponse, GetNetworkTelemetryErrorBody]`
- **Error**: `GetNetworkTelemetryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetNetworkTelemetryResponse` | `amazon_cloud_wan/models/get_network_telemetry_response.py` |
| `GetNetworkTelemetryErrorBody` | `amazon_cloud_wan/errors/get_network_telemetry_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.get_route_analysis

- **Route**: `GET /global-networks/{GlobalNetworkId}/route-analyses/{RouteAnalysisId}`
- **Auth**: `sigv4`
- **Signature**: `def get_route_analysis(global_network_id: str, route_analysis_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`, `route_analysis_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `route_analysis_id` — path `RouteAnalysisId`
- **Returns (parsed)**: `GetRouteAnalysisResponse`
- **Returns (raw)**: `ApiResult[GetRouteAnalysisResponse, GetRouteAnalysisErrorBody]`
- **Error**: `GetRouteAnalysisErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRouteAnalysisResponse` | `amazon_cloud_wan/models/get_route_analysis_response.py` |
| `GetRouteAnalysisErrorBody` | `amazon_cloud_wan/errors/get_route_analysis_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.get_site_to_site_vpn_attachment

- **Route**: `GET /site-to-site-vpn-attachments/{AttachmentId}`
- **Auth**: `sigv4`
- **Signature**: `def get_site_to_site_vpn_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `attachment_id`
- **Params**: `attachment_id` — path `AttachmentId`
- **Returns (parsed)**: `GetSiteToSiteVpnAttachmentResponse`
- **Returns (raw)**: `ApiResult[GetSiteToSiteVpnAttachmentResponse, GetSiteToSiteVpnAttachmentErrorBody]`
- **Error**: `GetSiteToSiteVpnAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSiteToSiteVpnAttachmentResponse` | `amazon_cloud_wan/models/get_site_to_site_vpn_attachment_response.py` |
| `GetSiteToSiteVpnAttachmentErrorBody` | `amazon_cloud_wan/errors/get_site_to_site_vpn_attachment_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.get_transit_gateway_peering

- **Route**: `GET /transit-gateway-peerings/{PeeringId}`
- **Auth**: `sigv4`
- **Signature**: `def get_transit_gateway_peering(peering_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `peering_id`
- **Params**: `peering_id` — path `PeeringId`
- **Returns (parsed)**: `GetTransitGatewayPeeringResponse`
- **Returns (raw)**: `ApiResult[GetTransitGatewayPeeringResponse, GetTransitGatewayPeeringErrorBody]`
- **Error**: `GetTransitGatewayPeeringErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTransitGatewayPeeringResponse` | `amazon_cloud_wan/models/get_transit_gateway_peering_response.py` |
| `GetTransitGatewayPeeringErrorBody` | `amazon_cloud_wan/errors/get_transit_gateway_peering_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.get_transit_gateway_route_table_attachment

- **Route**: `GET /transit-gateway-route-table-attachments/{AttachmentId}`
- **Auth**: `sigv4`
- **Signature**: `def get_transit_gateway_route_table_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `attachment_id`
- **Params**: `attachment_id` — path `AttachmentId`
- **Returns (parsed)**: `GetTransitGatewayRouteTableAttachmentResponse`
- **Returns (raw)**: `ApiResult[GetTransitGatewayRouteTableAttachmentResponse, GetTransitGatewayRouteTableAttachmentErrorBody]`
- **Error**: `GetTransitGatewayRouteTableAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTransitGatewayRouteTableAttachmentResponse` | `amazon_cloud_wan/models/get_transit_gateway_route_table_attachment_response.py` |
| `GetTransitGatewayRouteTableAttachmentErrorBody` | `amazon_cloud_wan/errors/get_transit_gateway_route_table_attachment_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.list_attachment_nat_configurations

- **Route**: `POST /nat-configurations`
- **Auth**: `sigv4`
- **Signature**: `def list_attachment_nat_configurations(*, body: NatConfigurationsRequest | NatConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListAttachmentNatConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListAttachmentNatConfigurationsResponse, ListAttachmentNatConfigurationsErrorBody]`
- **Error**: `ListAttachmentNatConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NatConfigurationsRequest` | `amazon_cloud_wan/models/nat_configurations_request.py` |
| `NatConfigurationsRequestDict` | `amazon_cloud_wan/models/nat_configurations_request.py` |
| `ListAttachmentNatConfigurationsResponse` | `amazon_cloud_wan/models/list_attachment_nat_configurations_response.py` |
| `ListAttachmentNatConfigurationsErrorBody` | `amazon_cloud_wan/errors/list_attachment_nat_configurations_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.list_attachment_routing_policy_associations

- **Route**: `GET /routing-policy-label/core-network/{CoreNetworkId}`
- **Auth**: `sigv4`
- **Signature**: `def list_attachment_routing_policy_associations(core_network_id: str, *, attachment_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`
- **Params**: `core_network_id` — path `CoreNetworkId` · `attachment_id` — query `attachmentId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAttachmentRoutingPolicyAssociationsResponse`
- **Returns (raw)**: `ApiResult[ListAttachmentRoutingPolicyAssociationsResponse, ListAttachmentRoutingPolicyAssociationsErrorBody]`
- **Error**: `ListAttachmentRoutingPolicyAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAttachmentRoutingPolicyAssociationsResponse` | `amazon_cloud_wan/models/list_attachment_routing_policy_associations_response.py` |
| `ListAttachmentRoutingPolicyAssociationsErrorBody` | `amazon_cloud_wan/errors/list_attachment_routing_policy_associations_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.list_attachments

- **Route**: `GET /attachments`
- **Auth**: `sigv4`
- **Signature**: `def list_attachments(*, core_network_id: str | None = None, attachment_type: AttachmentTypeListAttachmentsOrStr | None = None, edge_location: str | None = None, state: StateListAttachmentsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `core_network_id` — query `coreNetworkId` · `attachment_type` — query `attachmentType` · `edge_location` — query `edgeLocation` · `state` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAttachmentsResponse`
- **Returns (raw)**: `ApiResult[ListAttachmentsResponse, ListAttachmentsErrorBody]`
- **Error**: `ListAttachmentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttachmentTypeListAttachmentsOrStr` | `amazon_cloud_wan/models/enums/attachment_type_list_attachments.py` |
| `StateListAttachmentsOrStr` | `amazon_cloud_wan/models/enums/state_list_attachments.py` |
| `ListAttachmentsResponse` | `amazon_cloud_wan/models/list_attachments_response.py` |
| `ListAttachmentsErrorBody` | `amazon_cloud_wan/errors/list_attachments_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.list_core_network_policy_versions

- **Route**: `GET /core-networks/{CoreNetworkId}/core-network-policy-versions`
- **Auth**: `sigv4`
- **Signature**: `def list_core_network_policy_versions(core_network_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`
- **Params**: `core_network_id` — path `CoreNetworkId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListCoreNetworkPolicyVersionsResponse`
- **Returns (raw)**: `ApiResult[ListCoreNetworkPolicyVersionsResponse, ListCoreNetworkPolicyVersionsErrorBody]`
- **Error**: `ListCoreNetworkPolicyVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCoreNetworkPolicyVersionsResponse` | `amazon_cloud_wan/models/list_core_network_policy_versions_response.py` |
| `ListCoreNetworkPolicyVersionsErrorBody` | `amazon_cloud_wan/errors/list_core_network_policy_versions_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.list_core_network_prefix_list_associations

- **Route**: `GET /prefix-list/core-network/{CoreNetworkId}`
- **Auth**: `sigv4`
- **Signature**: `def list_core_network_prefix_list_associations(core_network_id: str, *, prefix_list_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`
- **Params**: `core_network_id` — path `CoreNetworkId` · `prefix_list_arn` — query `prefixListArn` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListCoreNetworkPrefixListAssociationsResponse`
- **Returns (raw)**: `ApiResult[ListCoreNetworkPrefixListAssociationsResponse, ListCoreNetworkPrefixListAssociationsErrorBody]`
- **Error**: `ListCoreNetworkPrefixListAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCoreNetworkPrefixListAssociationsResponse` | `amazon_cloud_wan/models/list_core_network_prefix_list_associations_response.py` |
| `ListCoreNetworkPrefixListAssociationsErrorBody` | `amazon_cloud_wan/errors/list_core_network_prefix_list_associations_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.list_core_network_routing_information

- **Route**: `POST /core-networks/{CoreNetworkId}/core-network-routing-information`
- **Auth**: `sigv4`
- **Signature**: `def list_core_network_routing_information(core_network_id: str, *, max_results: int | None = None, next_token: str | None = None, body: CoreNetworksCoreNetworkRoutingInformationRequest | CoreNetworksCoreNetworkRoutingInformationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`
- **Params**: `core_network_id` — path `CoreNetworkId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListCoreNetworkRoutingInformationResponse`
- **Returns (raw)**: `ApiResult[ListCoreNetworkRoutingInformationResponse, ListCoreNetworkRoutingInformationErrorBody]`
- **Error**: `ListCoreNetworkRoutingInformationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CoreNetworksCoreNetworkRoutingInformationRequest` | `amazon_cloud_wan/models/core_networks_core_network_routing_information_request.py` |
| `CoreNetworksCoreNetworkRoutingInformationRequestDict` | `amazon_cloud_wan/models/core_networks_core_network_routing_information_request.py` |
| `ListCoreNetworkRoutingInformationResponse` | `amazon_cloud_wan/models/list_core_network_routing_information_response.py` |
| `ListCoreNetworkRoutingInformationErrorBody` | `amazon_cloud_wan/errors/list_core_network_routing_information_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.list_organization_service_access_status

- **Route**: `GET /organizations/service-access`
- **Auth**: `sigv4`
- **Signature**: `def list_organization_service_access_status(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListOrganizationServiceAccessStatusResponse`
- **Returns (raw)**: `ApiResult[ListOrganizationServiceAccessStatusResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ListOrganizationServiceAccessStatusResponse` | `amazon_cloud_wan/models/list_organization_service_access_status_response.py` |

### client.operations.list_peerings

- **Route**: `GET /peerings`
- **Auth**: `sigv4`
- **Signature**: `def list_peerings(*, core_network_id: str | None = None, peering_type: PeeringTypeListPeeringsOrStr | None = None, edge_location: str | None = None, state: StateListPeeringsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `core_network_id` — query `coreNetworkId` · `peering_type` — query `peeringType` · `edge_location` — query `edgeLocation` · `state` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPeeringsResponse`
- **Returns (raw)**: `ApiResult[ListPeeringsResponse, ListPeeringsErrorBody]`
- **Error**: `ListPeeringsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PeeringTypeListPeeringsOrStr` | `amazon_cloud_wan/models/enums/peering_type_list_peerings.py` |
| `StateListPeeringsOrStr` | `amazon_cloud_wan/models/enums/state_list_peerings.py` |
| `ListPeeringsResponse` | `amazon_cloud_wan/models/list_peerings_response.py` |
| `ListPeeringsErrorBody` | `amazon_cloud_wan/errors/list_peerings_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.put_attachment_routing_policy_label

- **Route**: `POST /routing-policy-label`
- **Auth**: `sigv4`
- **Signature**: `def put_attachment_routing_policy_label(*, body: RoutingPolicyLabelRequest | RoutingPolicyLabelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutAttachmentRoutingPolicyLabelResponse`
- **Returns (raw)**: `ApiResult[PutAttachmentRoutingPolicyLabelResponse, PutAttachmentRoutingPolicyLabelErrorBody]`
- **Error**: `PutAttachmentRoutingPolicyLabelErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoutingPolicyLabelRequest` | `amazon_cloud_wan/models/routing_policy_label_request.py` |
| `RoutingPolicyLabelRequestDict` | `amazon_cloud_wan/models/routing_policy_label_request.py` |
| `PutAttachmentRoutingPolicyLabelResponse` | `amazon_cloud_wan/models/put_attachment_routing_policy_label_response.py` |
| `PutAttachmentRoutingPolicyLabelErrorBody` | `amazon_cloud_wan/errors/put_attachment_routing_policy_label_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.put_core_network_policy

- **Route**: `POST /core-networks/{CoreNetworkId}/core-network-policy`
- **Auth**: `sigv4`
- **Signature**: `def put_core_network_policy(core_network_id: str, *, body: CoreNetworksCoreNetworkPolicyRequest | CoreNetworksCoreNetworkPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`
- **Params**: `core_network_id` — path `CoreNetworkId` · `body` — JSON body
- **Returns (parsed)**: `PutCoreNetworkPolicyResponse`
- **Returns (raw)**: `ApiResult[PutCoreNetworkPolicyResponse, PutCoreNetworkPolicyErrorBody]`
- **Error**: `PutCoreNetworkPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `CoreNetworkPolicyException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CoreNetworksCoreNetworkPolicyRequest` | `amazon_cloud_wan/models/core_networks_core_network_policy_request.py` |
| `CoreNetworksCoreNetworkPolicyRequestDict` | `amazon_cloud_wan/models/core_networks_core_network_policy_request.py` |
| `PutCoreNetworkPolicyResponse` | `amazon_cloud_wan/models/put_core_network_policy_response.py` |
| `PutCoreNetworkPolicyErrorBody` | `amazon_cloud_wan/errors/put_core_network_policy_error.py` |
| `CoreNetworkPolicyException` | `amazon_cloud_wan/models/core_network_policy_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.reject_attachment

- **Route**: `POST /attachments/{AttachmentId}/reject`
- **Auth**: `sigv4`
- **Signature**: `def reject_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `attachment_id`
- **Params**: `attachment_id` — path `AttachmentId`
- **Returns (parsed)**: `RejectAttachmentResponse`
- **Returns (raw)**: `ApiResult[RejectAttachmentResponse, RejectAttachmentErrorBody]`
- **Error**: `RejectAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RejectAttachmentResponse` | `amazon_cloud_wan/models/reject_attachment_response.py` |
| `RejectAttachmentErrorBody` | `amazon_cloud_wan/errors/reject_attachment_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.remove_attachment_routing_policy_label

- **Route**: `DELETE /routing-policy-label/core-network/{CoreNetworkId}/attachment/{AttachmentId}`
- **Auth**: `sigv4`
- **Signature**: `def remove_attachment_routing_policy_label(core_network_id: str, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`, `attachment_id`
- **Params**: `core_network_id` — path `CoreNetworkId` · `attachment_id` — path `AttachmentId`
- **Returns (parsed)**: `RemoveAttachmentRoutingPolicyLabelResponse`
- **Returns (raw)**: `ApiResult[RemoveAttachmentRoutingPolicyLabelResponse, RemoveAttachmentRoutingPolicyLabelErrorBody]`
- **Error**: `RemoveAttachmentRoutingPolicyLabelErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RemoveAttachmentRoutingPolicyLabelResponse` | `amazon_cloud_wan/models/remove_attachment_routing_policy_label_response.py` |
| `RemoveAttachmentRoutingPolicyLabelErrorBody` | `amazon_cloud_wan/errors/remove_attachment_routing_policy_label_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.restore_core_network_policy_version

- **Route**: `POST /core-networks/{CoreNetworkId}/core-network-policy-versions/{PolicyVersionId}/restore`
- **Auth**: `sigv4`
- **Signature**: `def restore_core_network_policy_version(core_network_id: str, policy_version_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_network_id`, `policy_version_id`
- **Params**: `core_network_id` — path `CoreNetworkId` · `policy_version_id` — path `PolicyVersionId`
- **Returns (parsed)**: `RestoreCoreNetworkPolicyVersionResponse`
- **Returns (raw)**: `ApiResult[RestoreCoreNetworkPolicyVersionResponse, RestoreCoreNetworkPolicyVersionErrorBody]`
- **Error**: `RestoreCoreNetworkPolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestoreCoreNetworkPolicyVersionResponse` | `amazon_cloud_wan/models/restore_core_network_policy_version_response.py` |
| `RestoreCoreNetworkPolicyVersionErrorBody` | `amazon_cloud_wan/errors/restore_core_network_policy_version_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.start_organization_service_access_update

- **Route**: `POST /organizations/service-access`
- **Auth**: `sigv4`
- **Signature**: `def start_organization_service_access_update(*, body: OrganizationsServiceAccessRequest | OrganizationsServiceAccessRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartOrganizationServiceAccessUpdateResponse`
- **Returns (raw)**: `ApiResult[StartOrganizationServiceAccessUpdateResponse, StartOrganizationServiceAccessUpdateErrorBody]`
- **Error**: `StartOrganizationServiceAccessUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationsServiceAccessRequest` | `amazon_cloud_wan/models/organizations_service_access_request.py` |
| `OrganizationsServiceAccessRequestDict` | `amazon_cloud_wan/models/organizations_service_access_request.py` |
| `StartOrganizationServiceAccessUpdateResponse` | `amazon_cloud_wan/models/start_organization_service_access_update_response.py` |
| `StartOrganizationServiceAccessUpdateErrorBody` | `amazon_cloud_wan/errors/start_organization_service_access_update_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.start_route_analysis

- **Route**: `POST /global-networks/{GlobalNetworkId}/route-analyses`
- **Auth**: `sigv4`
- **Signature**: `def start_route_analysis(global_network_id: str, *, body: GlobalNetworksRouteAnalysesRequest | GlobalNetworksRouteAnalysesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `body` — JSON body
- **Returns (parsed)**: `StartRouteAnalysisResponse`
- **Returns (raw)**: `ApiResult[StartRouteAnalysisResponse, StartRouteAnalysisErrorBody]`
- **Error**: `StartRouteAnalysisErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksRouteAnalysesRequest` | `amazon_cloud_wan/models/global_networks_route_analyses_request.py` |
| `GlobalNetworksRouteAnalysesRequestDict` | `amazon_cloud_wan/models/global_networks_route_analyses_request.py` |
| `StartRouteAnalysisResponse` | `amazon_cloud_wan/models/start_route_analysis_response.py` |
| `StartRouteAnalysisErrorBody` | `amazon_cloud_wan/errors/start_route_analysis_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.update_attachment_nat_configuration

- **Route**: `PATCH /attachments/{AttachmentId}/nat-configuration`
- **Auth**: `sigv4`
- **Signature**: `def update_attachment_nat_configuration(attachment_id: str, *, body: AttachmentsNatConfigurationRequest | AttachmentsNatConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `attachment_id`
- **Params**: `attachment_id` — path `AttachmentId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAttachmentNatConfigurationResponse`
- **Returns (raw)**: `ApiResult[UpdateAttachmentNatConfigurationResponse, UpdateAttachmentNatConfigurationErrorBody]`
- **Error**: `UpdateAttachmentNatConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttachmentsNatConfigurationRequest` | `amazon_cloud_wan/models/attachments_nat_configuration_request.py` |
| `AttachmentsNatConfigurationRequestDict` | `amazon_cloud_wan/models/attachments_nat_configuration_request.py` |
| `UpdateAttachmentNatConfigurationResponse` | `amazon_cloud_wan/models/update_attachment_nat_configuration_response.py` |
| `UpdateAttachmentNatConfigurationErrorBody` | `amazon_cloud_wan/errors/update_attachment_nat_configuration_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.operations.update_network_resource_metadata

- **Route**: `PATCH /global-networks/{GlobalNetworkId}/network-resources/{ResourceArn}/metadata`
- **Auth**: `sigv4`
- **Signature**: `def update_network_resource_metadata(global_network_id: str, resource_arn: str, *, body: GlobalNetworksNetworkResourcesMetadataRequest | GlobalNetworksNetworkResourcesMetadataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`, `resource_arn`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `resource_arn` — path `ResourceArn` · `body` — JSON body
- **Returns (parsed)**: `UpdateNetworkResourceMetadataResponse`
- **Returns (raw)**: `ApiResult[UpdateNetworkResourceMetadataResponse, UpdateNetworkResourceMetadataErrorBody]`
- **Error**: `UpdateNetworkResourceMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksNetworkResourcesMetadataRequest` | `amazon_cloud_wan/models/global_networks_network_resources_metadata_request.py` |
| `GlobalNetworksNetworkResourcesMetadataRequestDict` | `amazon_cloud_wan/models/global_networks_network_resources_metadata_request.py` |
| `UpdateNetworkResourceMetadataResponse` | `amazon_cloud_wan/models/update_network_resource_metadata_response.py` |
| `UpdateNetworkResourceMetadataErrorBody` | `amazon_cloud_wan/errors/update_network_resource_metadata_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

