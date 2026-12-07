<!-- Generated file — do not edit; regenerated with the SDK. -->

# Sites — operations

Accessor: `client.sites` · Source: `amazon_cloud_wan/apis/sites.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.sites.create_site

- **Route**: `POST /global-networks/{GlobalNetworkId}/sites`
- **Auth**: `sigv4`
- **Signature**: `def create_site(global_network_id: str, *, body: GlobalNetworksSitesRequest | GlobalNetworksSitesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `body` — JSON body
- **Returns (parsed)**: `CreateSiteResponse`
- **Returns (raw)**: `ApiResult[CreateSiteResponse, CreateSiteErrorBody]`
- **Error**: `CreateSiteErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksSitesRequest` | `amazon_cloud_wan/models/global_networks_sites_request.py` |
| `GlobalNetworksSitesRequestDict` | `amazon_cloud_wan/models/global_networks_sites_request.py` |
| `CreateSiteResponse` | `amazon_cloud_wan/models/create_site_response.py` |
| `CreateSiteErrorBody` | `amazon_cloud_wan/errors/create_site_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.sites.delete_site

- **Route**: `DELETE /global-networks/{GlobalNetworkId}/sites/{SiteId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_site(global_network_id: str, site_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`, `site_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `site_id` — path `SiteId`
- **Returns (parsed)**: `DeleteSiteResponse`
- **Returns (raw)**: `ApiResult[DeleteSiteResponse, DeleteSiteErrorBody]`
- **Error**: `DeleteSiteErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSiteResponse` | `amazon_cloud_wan/models/delete_site_response.py` |
| `DeleteSiteErrorBody` | `amazon_cloud_wan/errors/delete_site_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.sites.get_sites

- **Route**: `GET /global-networks/{GlobalNetworkId}/sites`
- **Auth**: `sigv4`
- **Signature**: `def get_sites(global_network_id: str, *, site_ids: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `site_ids` — query `siteIds` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetSitesResponse`
- **Returns (raw)**: `ApiResult[GetSitesResponse, GetSitesErrorBody]`
- **Error**: `GetSitesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSitesResponse` | `amazon_cloud_wan/models/get_sites_response.py` |
| `GetSitesErrorBody` | `amazon_cloud_wan/errors/get_sites_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.sites.update_site

- **Route**: `PATCH /global-networks/{GlobalNetworkId}/sites/{SiteId}`
- **Auth**: `sigv4`
- **Signature**: `def update_site(global_network_id: str, site_id: str, *, body: GlobalNetworksSitesRequestUpdateSite | GlobalNetworksSitesRequestUpdateSiteDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`, `site_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `site_id` — path `SiteId` · `body` — JSON body
- **Returns (parsed)**: `UpdateSiteResponse`
- **Returns (raw)**: `ApiResult[UpdateSiteResponse, UpdateSiteErrorBody]`
- **Error**: `UpdateSiteErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksSitesRequestUpdateSite` | `amazon_cloud_wan/models/global_networks_sites_request_update_site.py` |
| `GlobalNetworksSitesRequestUpdateSiteDict` | `amazon_cloud_wan/models/global_networks_sites_request_update_site.py` |
| `UpdateSiteResponse` | `amazon_cloud_wan/models/update_site_response.py` |
| `UpdateSiteErrorBody` | `amazon_cloud_wan/errors/update_site_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

