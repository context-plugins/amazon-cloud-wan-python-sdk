<!-- Generated file — do not edit; regenerated with the SDK. -->

# Links — operations

Accessor: `client.links` · Source: `amazon_cloud_wan/apis/links.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.links.create_link

- **Route**: `POST /global-networks/{GlobalNetworkId}/links`
- **Auth**: `sigv4`
- **Signature**: `def create_link(global_network_id: str, *, body: GlobalNetworksLinksRequest | GlobalNetworksLinksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `body` — JSON body
- **Returns (parsed)**: `CreateLinkResponse`
- **Returns (raw)**: `ApiResult[CreateLinkResponse, CreateLinkErrorBody]`
- **Error**: `CreateLinkErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksLinksRequest` | `amazon_cloud_wan/models/global_networks_links_request.py` |
| `GlobalNetworksLinksRequestDict` | `amazon_cloud_wan/models/global_networks_links_request.py` |
| `CreateLinkResponse` | `amazon_cloud_wan/models/create_link_response.py` |
| `CreateLinkErrorBody` | `amazon_cloud_wan/errors/create_link_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.links.delete_link

- **Route**: `DELETE /global-networks/{GlobalNetworkId}/links/{LinkId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_link(global_network_id: str, link_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`, `link_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `link_id` — path `LinkId`
- **Returns (parsed)**: `DeleteLinkResponse`
- **Returns (raw)**: `ApiResult[DeleteLinkResponse, DeleteLinkErrorBody]`
- **Error**: `DeleteLinkErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteLinkResponse` | `amazon_cloud_wan/models/delete_link_response.py` |
| `DeleteLinkErrorBody` | `amazon_cloud_wan/errors/delete_link_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.links.get_links

- **Route**: `GET /global-networks/{GlobalNetworkId}/links`
- **Auth**: `sigv4`
- **Signature**: `def get_links(global_network_id: str, *, link_ids: list[str] | None = None, site_id: str | None = None, type_: str | None = None, provider: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `link_ids` — query `linkIds` · `site_id` — query `siteId` · `type_` — query `type` · `provider` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetLinksResponse`
- **Returns (raw)**: `ApiResult[GetLinksResponse, GetLinksErrorBody]`
- **Error**: `GetLinksErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLinksResponse` | `amazon_cloud_wan/models/get_links_response.py` |
| `GetLinksErrorBody` | `amazon_cloud_wan/errors/get_links_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.links.update_link

- **Route**: `PATCH /global-networks/{GlobalNetworkId}/links/{LinkId}`
- **Auth**: `sigv4`
- **Signature**: `def update_link(global_network_id: str, link_id: str, *, body: GlobalNetworksLinksRequestUpdateLink | GlobalNetworksLinksRequestUpdateLinkDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`, `link_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `link_id` — path `LinkId` · `body` — JSON body
- **Returns (parsed)**: `UpdateLinkResponse`
- **Returns (raw)**: `ApiResult[UpdateLinkResponse, UpdateLinkErrorBody]`
- **Error**: `UpdateLinkErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksLinksRequestUpdateLink` | `amazon_cloud_wan/models/global_networks_links_request_update_link.py` |
| `GlobalNetworksLinksRequestUpdateLinkDict` | `amazon_cloud_wan/models/global_networks_links_request_update_link.py` |
| `UpdateLinkResponse` | `amazon_cloud_wan/models/update_link_response.py` |
| `UpdateLinkErrorBody` | `amazon_cloud_wan/errors/update_link_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

