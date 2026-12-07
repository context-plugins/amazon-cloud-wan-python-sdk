<!-- Generated file — do not edit; regenerated with the SDK. -->

# LinkAssociations — operations

Accessor: `client.link_associations` · Source: `amazon_cloud_wan/apis/link_associations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.link_associations.associate_link

- **Route**: `POST /global-networks/{GlobalNetworkId}/link-associations`
- **Auth**: `sigv4`
- **Signature**: `def associate_link(global_network_id: str, *, body: GlobalNetworksLinkAssociationsRequest | GlobalNetworksLinkAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `body` — JSON body
- **Returns (parsed)**: `AssociateLinkResponse`
- **Returns (raw)**: `ApiResult[AssociateLinkResponse, AssociateLinkErrorBody]`
- **Error**: `AssociateLinkErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksLinkAssociationsRequest` | `amazon_cloud_wan/models/global_networks_link_associations_request.py` |
| `GlobalNetworksLinkAssociationsRequestDict` | `amazon_cloud_wan/models/global_networks_link_associations_request.py` |
| `AssociateLinkResponse` | `amazon_cloud_wan/models/associate_link_response.py` |
| `AssociateLinkErrorBody` | `amazon_cloud_wan/errors/associate_link_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.link_associations.disassociate_link

- **Route**: `DELETE /global-networks/{GlobalNetworkId}/link-associations`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_link(global_network_id: str, device_id: str, link_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`, `device_id`, `link_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `device_id` — query `deviceId` · `link_id` — query `linkId`
- **Returns (parsed)**: `DisassociateLinkResponse`
- **Returns (raw)**: `ApiResult[DisassociateLinkResponse, DisassociateLinkErrorBody]`
- **Error**: `DisassociateLinkErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateLinkResponse` | `amazon_cloud_wan/models/disassociate_link_response.py` |
| `DisassociateLinkErrorBody` | `amazon_cloud_wan/errors/disassociate_link_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.link_associations.get_link_associations

- **Route**: `GET /global-networks/{GlobalNetworkId}/link-associations`
- **Auth**: `sigv4`
- **Signature**: `def get_link_associations(global_network_id: str, *, device_id: str | None = None, link_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `device_id` — query `deviceId` · `link_id` — query `linkId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetLinkAssociationsResponse`
- **Returns (raw)**: `ApiResult[GetLinkAssociationsResponse, GetLinkAssociationsErrorBody]`
- **Error**: `GetLinkAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLinkAssociationsResponse` | `amazon_cloud_wan/models/get_link_associations_response.py` |
| `GetLinkAssociationsErrorBody` | `amazon_cloud_wan/errors/get_link_associations_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

