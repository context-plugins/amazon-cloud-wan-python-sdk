<!-- Generated file — do not edit; regenerated with the SDK. -->

# DirectConnectGatewayAttachments — operations

Accessor: `client.direct_connect_gateway_attachments` · Source: `amazon_cloud_wan/apis/direct_connect_gateway_attachments.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.direct_connect_gateway_attachments.create_direct_connect_gateway_attachment

- **Route**: `POST /direct-connect-gateway-attachments`
- **Auth**: `sigv4`
- **Signature**: `def create_direct_connect_gateway_attachment(*, body: DirectConnectGatewayAttachmentsRequest | DirectConnectGatewayAttachmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDirectConnectGatewayAttachmentResponse`
- **Returns (raw)**: `ApiResult[CreateDirectConnectGatewayAttachmentResponse, CreateDirectConnectGatewayAttachmentErrorBody]`
- **Error**: `CreateDirectConnectGatewayAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DirectConnectGatewayAttachmentsRequest` | `amazon_cloud_wan/models/direct_connect_gateway_attachments_request.py` |
| `DirectConnectGatewayAttachmentsRequestDict` | `amazon_cloud_wan/models/direct_connect_gateway_attachments_request.py` |
| `CreateDirectConnectGatewayAttachmentResponse` | `amazon_cloud_wan/models/create_direct_connect_gateway_attachment_response.py` |
| `CreateDirectConnectGatewayAttachmentErrorBody` | `amazon_cloud_wan/errors/create_direct_connect_gateway_attachment_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.direct_connect_gateway_attachments.get_direct_connect_gateway_attachment

- **Route**: `GET /direct-connect-gateway-attachments/{AttachmentId}`
- **Auth**: `sigv4`
- **Signature**: `def get_direct_connect_gateway_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `attachment_id`
- **Params**: `attachment_id` — path `AttachmentId`
- **Returns (parsed)**: `GetDirectConnectGatewayAttachmentResponse`
- **Returns (raw)**: `ApiResult[GetDirectConnectGatewayAttachmentResponse, GetDirectConnectGatewayAttachmentErrorBody]`
- **Error**: `GetDirectConnectGatewayAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDirectConnectGatewayAttachmentResponse` | `amazon_cloud_wan/models/get_direct_connect_gateway_attachment_response.py` |
| `GetDirectConnectGatewayAttachmentErrorBody` | `amazon_cloud_wan/errors/get_direct_connect_gateway_attachment_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.direct_connect_gateway_attachments.update_direct_connect_gateway_attachment

- **Route**: `PATCH /direct-connect-gateway-attachments/{AttachmentId}`
- **Auth**: `sigv4`
- **Signature**: `def update_direct_connect_gateway_attachment(attachment_id: str, *, body: DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachment | DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachmentDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `attachment_id`
- **Params**: `attachment_id` — path `AttachmentId` · `body` — JSON body
- **Returns (parsed)**: `UpdateDirectConnectGatewayAttachmentResponse`
- **Returns (raw)**: `ApiResult[UpdateDirectConnectGatewayAttachmentResponse, UpdateDirectConnectGatewayAttachmentErrorBody]`
- **Error**: `UpdateDirectConnectGatewayAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachment` | `amazon_cloud_wan/models/direct_connect_gateway_attachments_request_update_direct_connect_gateway_attachment.py` |
| `DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachmentDict` | `amazon_cloud_wan/models/direct_connect_gateway_attachments_request_update_direct_connect_gateway_attachment.py` |
| `UpdateDirectConnectGatewayAttachmentResponse` | `amazon_cloud_wan/models/update_direct_connect_gateway_attachment_response.py` |
| `UpdateDirectConnectGatewayAttachmentErrorBody` | `amazon_cloud_wan/errors/update_direct_connect_gateway_attachment_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

