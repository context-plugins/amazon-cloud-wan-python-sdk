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
from ..errors.create_connect_peer_error import CreateConnectPeerErrorBody, create_connect_peer_error_mapper
from ..errors.delete_connect_peer_error import DeleteConnectPeerErrorBody, delete_connect_peer_error_mapper
from ..errors.get_connect_peer_error import GetConnectPeerErrorBody, get_connect_peer_error_mapper
from ..errors.list_connect_peers_error import ListConnectPeersErrorBody, list_connect_peers_error_mapper
from ..models.connect_peers_request import ConnectPeersRequest, ConnectPeersRequestDict
from ..models.create_connect_peer_response import CreateConnectPeerResponse
from ..models.delete_connect_peer_response import DeleteConnectPeerResponse
from ..models.get_connect_peer_response import GetConnectPeerResponse
from ..models.list_connect_peers_response import ListConnectPeersResponse
from ..server.server import Server


class ConnectPeers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConnectPeersWithRawResponse(client, server, auth)

    def create_connect_peer(
        self,
        *,
        body: ConnectPeersRequest | ConnectPeersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConnectPeerResponse:
        """Creates a core network Connect peer for a specified core network connect attachment between a core network
        and an appliance. The peer address and transit gateway address must be the same IP address family (IPv4 or
        IPv6).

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
        return unwrap(self._with_raw_response.create_connect_peer(body=body, request_options=request_options))

    def delete_connect_peer(
        self, connect_peer_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteConnectPeerResponse:
        """Deletes a Connect peer.

        Args:
            connect_peer_id: The ID of the deleted Connect peer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_connect_peer(connect_peer_id, request_options=request_options))

    def get_connect_peer(
        self, connect_peer_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetConnectPeerResponse:
        """Returns information about a core network Connect peer.

        Args:
            connect_peer_id: The ID of the Connect peer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_connect_peer(connect_peer_id, request_options=request_options))

    def list_connect_peers(
        self,
        *,
        core_network_id: str | None = None,
        connect_attachment_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConnectPeersResponse:
        """Returns a list of core network Connect peers.

        Args:
            core_network_id: The ID of a core network.
            connect_attachment_id: The ID of the attachment.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_connect_peers(
                core_network_id=core_network_id,
                connect_attachment_id=connect_attachment_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ConnectPeersWithRawResponse:
        return self._with_raw_response


class AsyncConnectPeers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConnectPeersWithRawResponse(client, server, auth)

    async def create_connect_peer(
        self,
        *,
        body: ConnectPeersRequest | ConnectPeersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConnectPeerResponse:
        """Creates a core network Connect peer for a specified core network connect attachment between a core network
        and an appliance. The peer address and transit gateway address must be the same IP address family (IPv4 or
        IPv6).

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
        return unwrap(await self._with_raw_response.create_connect_peer(body=body, request_options=request_options))

    async def delete_connect_peer(
        self, connect_peer_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteConnectPeerResponse:
        """Deletes a Connect peer.

        Args:
            connect_peer_id: The ID of the deleted Connect peer.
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
            await self._with_raw_response.delete_connect_peer(connect_peer_id, request_options=request_options)
        )

    async def get_connect_peer(
        self, connect_peer_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetConnectPeerResponse:
        """Returns information about a core network Connect peer.

        Args:
            connect_peer_id: The ID of the Connect peer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_connect_peer(connect_peer_id, request_options=request_options))

    async def list_connect_peers(
        self,
        *,
        core_network_id: str | None = None,
        connect_attachment_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConnectPeersResponse:
        """Returns a list of core network Connect peers.

        Args:
            core_network_id: The ID of a core network.
            connect_attachment_id: The ID of the attachment.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_connect_peers(
                core_network_id=core_network_id,
                connect_attachment_id=connect_attachment_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConnectPeersWithRawResponse:
        return self._with_raw_response


class ConnectPeersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_connect_peer(
        self,
        *,
        body: ConnectPeersRequest | ConnectPeersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectPeerResponse, CreateConnectPeerErrorBody]:
        """Creates a core network Connect peer for a specified core network connect attachment between a core network
        and an appliance. The peer address and transit gateway address must be the same IP address family (IPv4 or
        IPv6).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connect-peers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectPeersRequest | ConnectPeersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConnectPeerResponse],
            error_mapper=create_connect_peer_error_mapper,
            request_options=request_options,
        )

    def delete_connect_peer(
        self, connect_peer_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteConnectPeerResponse, DeleteConnectPeerErrorBody]:
        """Deletes a Connect peer.

        Args:
            connect_peer_id: The ID of the deleted Connect peer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/connect-peers/{ConnectPeerId}"),
            path_params=[param[str]("ConnectPeerId", connect_peer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteConnectPeerResponse],
            error_mapper=delete_connect_peer_error_mapper,
            request_options=request_options,
        )

    def get_connect_peer(
        self, connect_peer_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetConnectPeerResponse, GetConnectPeerErrorBody]:
        """Returns information about a core network Connect peer.

        Args:
            connect_peer_id: The ID of the Connect peer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connect-peers/{ConnectPeerId}"),
            path_params=[param[str]("ConnectPeerId", connect_peer_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConnectPeerResponse],
            error_mapper=get_connect_peer_error_mapper,
            request_options=request_options,
        )

    def list_connect_peers(
        self,
        *,
        core_network_id: str | None = None,
        connect_attachment_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectPeersResponse, ListConnectPeersErrorBody]:
        """Returns a list of core network Connect peers.

        Args:
            core_network_id: The ID of a core network.
            connect_attachment_id: The ID of the attachment.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connect-peers"),
            query_params=[
                param[str | None]("coreNetworkId", core_network_id),
                param[str | None]("connectAttachmentId", connect_attachment_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConnectPeersResponse],
            error_mapper=list_connect_peers_error_mapper,
            request_options=request_options,
        )


class AsyncConnectPeersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_connect_peer(
        self,
        *,
        body: ConnectPeersRequest | ConnectPeersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectPeerResponse, CreateConnectPeerErrorBody]:
        """Creates a core network Connect peer for a specified core network connect attachment between a core network
        and an appliance. The peer address and transit gateway address must be the same IP address family (IPv4 or
        IPv6).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connect-peers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectPeersRequest | ConnectPeersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConnectPeerResponse],
            error_mapper=create_connect_peer_error_mapper,
            request_options=request_options,
        )

    async def delete_connect_peer(
        self, connect_peer_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteConnectPeerResponse, DeleteConnectPeerErrorBody]:
        """Deletes a Connect peer.

        Args:
            connect_peer_id: The ID of the deleted Connect peer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/connect-peers/{ConnectPeerId}"),
            path_params=[param[str]("ConnectPeerId", connect_peer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteConnectPeerResponse],
            error_mapper=delete_connect_peer_error_mapper,
            request_options=request_options,
        )

    async def get_connect_peer(
        self, connect_peer_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetConnectPeerResponse, GetConnectPeerErrorBody]:
        """Returns information about a core network Connect peer.

        Args:
            connect_peer_id: The ID of the Connect peer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connect-peers/{ConnectPeerId}"),
            path_params=[param[str]("ConnectPeerId", connect_peer_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConnectPeerResponse],
            error_mapper=get_connect_peer_error_mapper,
            request_options=request_options,
        )

    async def list_connect_peers(
        self,
        *,
        core_network_id: str | None = None,
        connect_attachment_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectPeersResponse, ListConnectPeersErrorBody]:
        """Returns a list of core network Connect peers.

        Args:
            core_network_id: The ID of a core network.
            connect_attachment_id: The ID of the attachment.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connect-peers"),
            query_params=[
                param[str | None]("coreNetworkId", core_network_id),
                param[str | None]("connectAttachmentId", connect_attachment_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConnectPeersResponse],
            error_mapper=list_connect_peers_error_mapper,
            request_options=request_options,
        )
