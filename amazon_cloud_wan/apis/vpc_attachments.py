from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_vpc_attachment_error import CreateVpcAttachmentErrorBody, create_vpc_attachment_error_mapper
from ..errors.get_vpc_attachment_error import GetVpcAttachmentErrorBody, get_vpc_attachment_error_mapper
from ..errors.update_vpc_attachment_error import UpdateVpcAttachmentErrorBody, update_vpc_attachment_error_mapper
from ..models.create_vpc_attachment_response import CreateVpcAttachmentResponse
from ..models.get_vpc_attachment_response import GetVpcAttachmentResponse
from ..models.update_vpc_attachment_response import UpdateVpcAttachmentResponse
from ..models.vpc_attachments_request import VpcAttachmentsRequest, VpcAttachmentsRequestDict
from ..models.vpc_attachments_request_update_vpc_attachment import (
    VpcAttachmentsRequestUpdateVpcAttachment,
    VpcAttachmentsRequestUpdateVpcAttachmentDict,
)
from ..server.server import Server


class VpcAttachments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpcAttachmentsWithRawResponse(client, server, auth)

    def create_vpc_attachment(
        self,
        *,
        body: VpcAttachmentsRequest | VpcAttachmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateVpcAttachmentResponse:
        """Creates a VPC attachment on an edge location of a core network.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.create_vpc_attachment(body=body, request_options=request_options))

    def get_vpc_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetVpcAttachmentResponse:
        """Returns information about a VPC attachment.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_vpc_attachment(attachment_id, request_options=request_options))

    def update_vpc_attachment(
        self,
        attachment_id: str,
        *,
        body: VpcAttachmentsRequestUpdateVpcAttachment | VpcAttachmentsRequestUpdateVpcAttachmentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateVpcAttachmentResponse:
        """Updates a VPC attachment.

        Args:
            attachment_id: The ID of the attachment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_vpc_attachment(attachment_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> VpcAttachmentsWithRawResponse:
        return self._with_raw_response


class AsyncVpcAttachments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpcAttachmentsWithRawResponse(client, server, auth)

    async def create_vpc_attachment(
        self,
        *,
        body: VpcAttachmentsRequest | VpcAttachmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateVpcAttachmentResponse:
        """Creates a VPC attachment on an edge location of a core network.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.create_vpc_attachment(body=body, request_options=request_options))

    async def get_vpc_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetVpcAttachmentResponse:
        """Returns information about a VPC attachment.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_vpc_attachment(attachment_id, request_options=request_options))

    async def update_vpc_attachment(
        self,
        attachment_id: str,
        *,
        body: VpcAttachmentsRequestUpdateVpcAttachment | VpcAttachmentsRequestUpdateVpcAttachmentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateVpcAttachmentResponse:
        """Updates a VPC attachment.

        Args:
            attachment_id: The ID of the attachment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_vpc_attachment(
                attachment_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncVpcAttachmentsWithRawResponse:
        return self._with_raw_response


class VpcAttachmentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_vpc_attachment(
        self,
        *,
        body: VpcAttachmentsRequest | VpcAttachmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateVpcAttachmentResponse, CreateVpcAttachmentErrorBody]:
        """Creates a VPC attachment on an edge location of a core network.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/vpc-attachments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VpcAttachmentsRequest | VpcAttachmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateVpcAttachmentResponse],
            error_mapper=create_vpc_attachment_error_mapper,
            request_options=request_options,
        )

    def get_vpc_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetVpcAttachmentResponse, GetVpcAttachmentErrorBody]:
        """Returns information about a VPC attachment.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/vpc-attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetVpcAttachmentResponse],
            error_mapper=get_vpc_attachment_error_mapper,
            request_options=request_options,
        )

    def update_vpc_attachment(
        self,
        attachment_id: str,
        *,
        body: VpcAttachmentsRequestUpdateVpcAttachment | VpcAttachmentsRequestUpdateVpcAttachmentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateVpcAttachmentResponse, UpdateVpcAttachmentErrorBody]:
        """Updates a VPC attachment.

        Args:
            attachment_id: The ID of the attachment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/vpc-attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                VpcAttachmentsRequestUpdateVpcAttachment | VpcAttachmentsRequestUpdateVpcAttachmentDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateVpcAttachmentResponse],
            error_mapper=update_vpc_attachment_error_mapper,
            request_options=request_options,
        )


class AsyncVpcAttachmentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_vpc_attachment(
        self,
        *,
        body: VpcAttachmentsRequest | VpcAttachmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateVpcAttachmentResponse, CreateVpcAttachmentErrorBody]:
        """Creates a VPC attachment on an edge location of a core network.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/vpc-attachments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VpcAttachmentsRequest | VpcAttachmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateVpcAttachmentResponse],
            error_mapper=create_vpc_attachment_error_mapper,
            request_options=request_options,
        )

    async def get_vpc_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetVpcAttachmentResponse, GetVpcAttachmentErrorBody]:
        """Returns information about a VPC attachment.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/vpc-attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetVpcAttachmentResponse],
            error_mapper=get_vpc_attachment_error_mapper,
            request_options=request_options,
        )

    async def update_vpc_attachment(
        self,
        attachment_id: str,
        *,
        body: VpcAttachmentsRequestUpdateVpcAttachment | VpcAttachmentsRequestUpdateVpcAttachmentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateVpcAttachmentResponse, UpdateVpcAttachmentErrorBody]:
        """Updates a VPC attachment.

        Args:
            attachment_id: The ID of the attachment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/vpc-attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                VpcAttachmentsRequestUpdateVpcAttachment | VpcAttachmentsRequestUpdateVpcAttachmentDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateVpcAttachmentResponse],
            error_mapper=update_vpc_attachment_error_mapper,
            request_options=request_options,
        )
