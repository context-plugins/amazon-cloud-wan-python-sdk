<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpcAttachments — operations

Accessor: `client.vpc_attachments` · Source: `amazon_cloud_wan/apis/vpc_attachments.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpc_attachments.create_vpc_attachment

- **Route**: `POST /vpc-attachments`
- **Auth**: `sigv4`
- **Signature**: `def create_vpc_attachment(*, body: VpcAttachmentsRequest | VpcAttachmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateVpcAttachmentResponse`
- **Returns (raw)**: `ApiResult[CreateVpcAttachmentResponse, CreateVpcAttachmentErrorBody]`
- **Error**: `CreateVpcAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VpcAttachmentsRequest` | `amazon_cloud_wan/models/vpc_attachments_request.py` |
| `VpcAttachmentsRequestDict` | `amazon_cloud_wan/models/vpc_attachments_request.py` |
| `CreateVpcAttachmentResponse` | `amazon_cloud_wan/models/create_vpc_attachment_response.py` |
| `CreateVpcAttachmentErrorBody` | `amazon_cloud_wan/errors/create_vpc_attachment_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.vpc_attachments.get_vpc_attachment

- **Route**: `GET /vpc-attachments/{AttachmentId}`
- **Auth**: `sigv4`
- **Signature**: `def get_vpc_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `attachment_id`
- **Params**: `attachment_id` — path `AttachmentId`
- **Returns (parsed)**: `GetVpcAttachmentResponse`
- **Returns (raw)**: `ApiResult[GetVpcAttachmentResponse, GetVpcAttachmentErrorBody]`
- **Error**: `GetVpcAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetVpcAttachmentResponse` | `amazon_cloud_wan/models/get_vpc_attachment_response.py` |
| `GetVpcAttachmentErrorBody` | `amazon_cloud_wan/errors/get_vpc_attachment_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

### client.vpc_attachments.update_vpc_attachment

- **Route**: `PATCH /vpc-attachments/{AttachmentId}`
- **Auth**: `sigv4`
- **Signature**: `def update_vpc_attachment(attachment_id: str, *, body: VpcAttachmentsRequestUpdateVpcAttachment | VpcAttachmentsRequestUpdateVpcAttachmentDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `attachment_id`
- **Params**: `attachment_id` — path `AttachmentId` · `body` — JSON body
- **Returns (parsed)**: `UpdateVpcAttachmentResponse`
- **Returns (raw)**: `ApiResult[UpdateVpcAttachmentResponse, UpdateVpcAttachmentErrorBody]`
- **Error**: `UpdateVpcAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VpcAttachmentsRequestUpdateVpcAttachment` | `amazon_cloud_wan/models/vpc_attachments_request_update_vpc_attachment.py` |
| `VpcAttachmentsRequestUpdateVpcAttachmentDict` | `amazon_cloud_wan/models/vpc_attachments_request_update_vpc_attachment.py` |
| `UpdateVpcAttachmentResponse` | `amazon_cloud_wan/models/update_vpc_attachment_response.py` |
| `UpdateVpcAttachmentErrorBody` | `amazon_cloud_wan/errors/update_vpc_attachment_error.py` |
| `ValidationException` | `amazon_cloud_wan/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloud_wan/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_cloud_wan/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloud_wan/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_cloud_wan/models/throttling_exception.py` |
| `InternalServerException` | `amazon_cloud_wan/models/internal_server_exception.py` |

