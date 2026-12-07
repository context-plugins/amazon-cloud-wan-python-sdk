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
from ..errors.create_direct_connect_gateway_attachment_error import (
    CreateDirectConnectGatewayAttachmentErrorBody,
    create_direct_connect_gateway_attachment_error_mapper,
)
from ..errors.get_direct_connect_gateway_attachment_error import (
    GetDirectConnectGatewayAttachmentErrorBody,
    get_direct_connect_gateway_attachment_error_mapper,
)
from ..errors.update_direct_connect_gateway_attachment_error import (
    UpdateDirectConnectGatewayAttachmentErrorBody,
    update_direct_connect_gateway_attachment_error_mapper,
)
from ..models.create_direct_connect_gateway_attachment_response import CreateDirectConnectGatewayAttachmentResponse
from ..models.direct_connect_gateway_attachments_request import (
    DirectConnectGatewayAttachmentsRequest,
    DirectConnectGatewayAttachmentsRequestDict,
)
from ..models.direct_connect_gateway_attachments_request_update_direct_connect_gateway_attachment import (
    DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachment,
    DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachmentDict,
)
from ..models.get_direct_connect_gateway_attachment_response import GetDirectConnectGatewayAttachmentResponse
from ..models.update_direct_connect_gateway_attachment_response import UpdateDirectConnectGatewayAttachmentResponse
from ..server.server import Server


class DirectConnectGatewayAttachments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DirectConnectGatewayAttachmentsWithRawResponse(client, server, auth)

    def create_direct_connect_gateway_attachment(
        self,
        *,
        body: DirectConnectGatewayAttachmentsRequest | DirectConnectGatewayAttachmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDirectConnectGatewayAttachmentResponse:
        """Creates an Amazon Web Services Direct Connect gateway attachment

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
        return unwrap(
            self._with_raw_response.create_direct_connect_gateway_attachment(body=body, request_options=request_options)
        )

    def get_direct_connect_gateway_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDirectConnectGatewayAttachmentResponse:
        """Returns information about a specific Amazon Web Services Direct Connect gateway attachment.

        Args:
            attachment_id: The ID of the Direct Connect gateway attachment that you want to see details about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_direct_connect_gateway_attachment(
                attachment_id, request_options=request_options
            ),
        )

    def update_direct_connect_gateway_attachment(
        self,
        attachment_id: str,
        *,
        body: (
            DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachment
            | DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachmentDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDirectConnectGatewayAttachmentResponse:
        """Updates the edge locations associated with an Amazon Web Services Direct Connect gateway attachment.

        Args:
            attachment_id: The ID of the Direct Connect gateway attachment for the updated edge locations.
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
            self._with_raw_response.update_direct_connect_gateway_attachment(
                attachment_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DirectConnectGatewayAttachmentsWithRawResponse:
        return self._with_raw_response


class AsyncDirectConnectGatewayAttachments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDirectConnectGatewayAttachmentsWithRawResponse(client, server, auth)

    async def create_direct_connect_gateway_attachment(
        self,
        *,
        body: DirectConnectGatewayAttachmentsRequest | DirectConnectGatewayAttachmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDirectConnectGatewayAttachmentResponse:
        """Creates an Amazon Web Services Direct Connect gateway attachment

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
        return unwrap(
            await self._with_raw_response.create_direct_connect_gateway_attachment(
                body=body, request_options=request_options
            ),
        )

    async def get_direct_connect_gateway_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDirectConnectGatewayAttachmentResponse:
        """Returns information about a specific Amazon Web Services Direct Connect gateway attachment.

        Args:
            attachment_id: The ID of the Direct Connect gateway attachment that you want to see details about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_direct_connect_gateway_attachment(
                attachment_id, request_options=request_options
            ),
        )

    async def update_direct_connect_gateway_attachment(
        self,
        attachment_id: str,
        *,
        body: (
            DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachment
            | DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachmentDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDirectConnectGatewayAttachmentResponse:
        """Updates the edge locations associated with an Amazon Web Services Direct Connect gateway attachment.

        Args:
            attachment_id: The ID of the Direct Connect gateway attachment for the updated edge locations.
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
            await self._with_raw_response.update_direct_connect_gateway_attachment(
                attachment_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDirectConnectGatewayAttachmentsWithRawResponse:
        return self._with_raw_response


class DirectConnectGatewayAttachmentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_direct_connect_gateway_attachment(
        self,
        *,
        body: DirectConnectGatewayAttachmentsRequest | DirectConnectGatewayAttachmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDirectConnectGatewayAttachmentResponse, CreateDirectConnectGatewayAttachmentErrorBody]:
        """Creates an Amazon Web Services Direct Connect gateway attachment

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/direct-connect-gateway-attachments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DirectConnectGatewayAttachmentsRequest | DirectConnectGatewayAttachmentsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDirectConnectGatewayAttachmentResponse],
            error_mapper=create_direct_connect_gateway_attachment_error_mapper,
            request_options=request_options,
        )

    def get_direct_connect_gateway_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDirectConnectGatewayAttachmentResponse, GetDirectConnectGatewayAttachmentErrorBody]:
        """Returns information about a specific Amazon Web Services Direct Connect gateway attachment.

        Args:
            attachment_id: The ID of the Direct Connect gateway attachment that you want to see details about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/direct-connect-gateway-attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDirectConnectGatewayAttachmentResponse],
            error_mapper=get_direct_connect_gateway_attachment_error_mapper,
            request_options=request_options,
        )

    def update_direct_connect_gateway_attachment(
        self,
        attachment_id: str,
        *,
        body: (
            DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachment
            | DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachmentDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDirectConnectGatewayAttachmentResponse, UpdateDirectConnectGatewayAttachmentErrorBody]:
        """Updates the edge locations associated with an Amazon Web Services Direct Connect gateway attachment.

        Args:
            attachment_id: The ID of the Direct Connect gateway attachment for the updated edge locations.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/direct-connect-gateway-attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachment
                    | DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachmentDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDirectConnectGatewayAttachmentResponse],
            error_mapper=update_direct_connect_gateway_attachment_error_mapper,
            request_options=request_options,
        )


class AsyncDirectConnectGatewayAttachmentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_direct_connect_gateway_attachment(
        self,
        *,
        body: DirectConnectGatewayAttachmentsRequest | DirectConnectGatewayAttachmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDirectConnectGatewayAttachmentResponse, CreateDirectConnectGatewayAttachmentErrorBody]:
        """Creates an Amazon Web Services Direct Connect gateway attachment

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/direct-connect-gateway-attachments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DirectConnectGatewayAttachmentsRequest | DirectConnectGatewayAttachmentsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDirectConnectGatewayAttachmentResponse],
            error_mapper=create_direct_connect_gateway_attachment_error_mapper,
            request_options=request_options,
        )

    async def get_direct_connect_gateway_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDirectConnectGatewayAttachmentResponse, GetDirectConnectGatewayAttachmentErrorBody]:
        """Returns information about a specific Amazon Web Services Direct Connect gateway attachment.

        Args:
            attachment_id: The ID of the Direct Connect gateway attachment that you want to see details about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/direct-connect-gateway-attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDirectConnectGatewayAttachmentResponse],
            error_mapper=get_direct_connect_gateway_attachment_error_mapper,
            request_options=request_options,
        )

    async def update_direct_connect_gateway_attachment(
        self,
        attachment_id: str,
        *,
        body: (
            DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachment
            | DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachmentDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDirectConnectGatewayAttachmentResponse, UpdateDirectConnectGatewayAttachmentErrorBody]:
        """Updates the edge locations associated with an Amazon Web Services Direct Connect gateway attachment.

        Args:
            attachment_id: The ID of the Direct Connect gateway attachment for the updated edge locations.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/direct-connect-gateway-attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachment
                    | DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachmentDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDirectConnectGatewayAttachmentResponse],
            error_mapper=update_direct_connect_gateway_attachment_error_mapper,
            request_options=request_options,
        )
