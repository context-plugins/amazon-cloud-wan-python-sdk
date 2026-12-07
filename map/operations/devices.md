<!-- Generated file — do not edit; regenerated with the SDK. -->

# Devices — operations

Accessor: `client.devices` · Source: `amazon_cloud_wan/apis/devices.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.devices.create_device

- **Route**: `POST /global-networks/{GlobalNetworkId}/devices`
- **Auth**: `sigv4`
- **Signature**: `def create_device(global_network_id: str, *, body: GlobalNetworksDevicesRequest | GlobalNetworksDevicesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `body` — JSON body
- **Returns (parsed)**: `CreateDeviceResponse`
- **Returns (raw)**: `ApiResult[CreateDeviceResponse, CreateDeviceErrorBody]`
- **Error**: `CreateDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksDevicesRequest` | `amazon_cloud_wan/models/global_networks_devices_request.py` |
| `GlobalNetworksDevicesRequestDict` | `amazon_cloud_wan/models/global_networks_devices_request.py` |
| `CreateDeviceResponse` | `amazon_cloud_wan/models/create_device_response.py` |
| `CreateDeviceErrorBody` | `amazon_cloud_wan/errors/create_device_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_cloud_wan/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.devices.delete_device

- **Route**: `DELETE /global-networks/{GlobalNetworkId}/devices/{DeviceId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_device(global_network_id: str, device_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`, `device_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `device_id` — path `DeviceId`
- **Returns (parsed)**: `DeleteDeviceResponse`
- **Returns (raw)**: `ApiResult[DeleteDeviceResponse, DeleteDeviceErrorBody]`
- **Error**: `DeleteDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDeviceResponse` | `amazon_cloud_wan/models/delete_device_response.py` |
| `DeleteDeviceErrorBody` | `amazon_cloud_wan/errors/delete_device_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.devices.get_devices

- **Route**: `GET /global-networks/{GlobalNetworkId}/devices`
- **Auth**: `sigv4`
- **Signature**: `def get_devices(global_network_id: str, *, device_ids: list[str] | None = None, site_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `device_ids` — query `deviceIds` · `site_id` — query `siteId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetDevicesResponse`
- **Returns (raw)**: `ApiResult[GetDevicesResponse, GetDevicesErrorBody]`
- **Error**: `GetDevicesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDevicesResponse` | `amazon_cloud_wan/models/get_devices_response.py` |
| `GetDevicesErrorBody` | `amazon_cloud_wan/errors/get_devices_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.devices.update_device

- **Route**: `PATCH /global-networks/{GlobalNetworkId}/devices/{DeviceId}`
- **Auth**: `sigv4`
- **Signature**: `def update_device(global_network_id: str, device_id: str, *, body: GlobalNetworksDevicesRequestUpdateDevice | GlobalNetworksDevicesRequestUpdateDeviceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `global_network_id`, `device_id`
- **Params**: `global_network_id` — path `GlobalNetworkId` · `device_id` — path `DeviceId` · `body` — JSON body
- **Returns (parsed)**: `UpdateDeviceResponse`
- **Returns (raw)**: `ApiResult[UpdateDeviceResponse, UpdateDeviceErrorBody]`
- **Error**: `UpdateDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GlobalNetworksDevicesRequestUpdateDevice` | `amazon_cloud_wan/models/global_networks_devices_request_update_device.py` |
| `GlobalNetworksDevicesRequestUpdateDeviceDict` | `amazon_cloud_wan/models/global_networks_devices_request_update_device.py` |
| `UpdateDeviceResponse` | `amazon_cloud_wan/models/update_device_response.py` |
| `UpdateDeviceErrorBody` | `amazon_cloud_wan/errors/update_device_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

