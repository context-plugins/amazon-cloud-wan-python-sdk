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
from ..errors.associate_connect_peer_error import AssociateConnectPeerErrorBody, associate_connect_peer_error_mapper
from ..errors.disassociate_connect_peer_error import (
    DisassociateConnectPeerErrorBody,
    disassociate_connect_peer_error_mapper,
)
from ..errors.get_connect_peer_associations_error import (
    GetConnectPeerAssociationsErrorBody,
    get_connect_peer_associations_error_mapper,
)
from ..models.associate_connect_peer_response import AssociateConnectPeerResponse
from ..models.disassociate_connect_peer_response import DisassociateConnectPeerResponse
from ..models.get_connect_peer_associations_response import GetConnectPeerAssociationsResponse
from ..models.global_networks_connect_peer_associations_request import (
    GlobalNetworksConnectPeerAssociationsRequest,
    GlobalNetworksConnectPeerAssociationsRequestDict,
)
from ..server.server import Server


class ConnectPeerAssociations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConnectPeerAssociationsWithRawResponse(client, server, auth)

    def associate_connect_peer(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksConnectPeerAssociationsRequest | GlobalNetworksConnectPeerAssociationsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateConnectPeerResponse:
        """Associates a core network Connect peer with a device and optionally, with a link. If you specify a link, it
        must be associated with the specified device. You can only associate core network Connect peers that have been
        created on a core network Connect attachment on a core network.

        Args:
            global_network_id: The ID of your global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_connect_peer(
                global_network_id, body=body, request_options=request_options
            ),
        )

    def disassociate_connect_peer(
        self, global_network_id: str, connect_peer_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DisassociateConnectPeerResponse:
        """Disassociates a core network Connect peer from a device and a link.

        Args:
            global_network_id: The ID of the global network.
            connect_peer_id: The ID of the Connect peer to disassociate from a device.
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
            self._with_raw_response.disassociate_connect_peer(
                global_network_id, connect_peer_id, request_options=request_options
            ),
        )

    def get_connect_peer_associations(
        self,
        global_network_id: str,
        *,
        connect_peer_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetConnectPeerAssociationsResponse:
        """Returns information about a core network Connect peer associations.

        Args:
            global_network_id: The ID of the global network.
            connect_peer_ids: The IDs of the Connect peers.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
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
            self._with_raw_response.get_connect_peer_associations(
                global_network_id,
                connect_peer_ids=connect_peer_ids,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ConnectPeerAssociationsWithRawResponse:
        return self._with_raw_response


class AsyncConnectPeerAssociations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConnectPeerAssociationsWithRawResponse(client, server, auth)

    async def associate_connect_peer(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksConnectPeerAssociationsRequest | GlobalNetworksConnectPeerAssociationsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateConnectPeerResponse:
        """Associates a core network Connect peer with a device and optionally, with a link. If you specify a link, it
        must be associated with the specified device. You can only associate core network Connect peers that have been
        created on a core network Connect attachment on a core network.

        Args:
            global_network_id: The ID of your global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_connect_peer(
                global_network_id, body=body, request_options=request_options
            ),
        )

    async def disassociate_connect_peer(
        self, global_network_id: str, connect_peer_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DisassociateConnectPeerResponse:
        """Disassociates a core network Connect peer from a device and a link.

        Args:
            global_network_id: The ID of the global network.
            connect_peer_id: The ID of the Connect peer to disassociate from a device.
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
            await self._with_raw_response.disassociate_connect_peer(
                global_network_id, connect_peer_id, request_options=request_options
            ),
        )

    async def get_connect_peer_associations(
        self,
        global_network_id: str,
        *,
        connect_peer_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetConnectPeerAssociationsResponse:
        """Returns information about a core network Connect peer associations.

        Args:
            global_network_id: The ID of the global network.
            connect_peer_ids: The IDs of the Connect peers.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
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
            await self._with_raw_response.get_connect_peer_associations(
                global_network_id,
                connect_peer_ids=connect_peer_ids,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConnectPeerAssociationsWithRawResponse:
        return self._with_raw_response


class ConnectPeerAssociationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_connect_peer(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksConnectPeerAssociationsRequest | GlobalNetworksConnectPeerAssociationsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateConnectPeerResponse, AssociateConnectPeerErrorBody]:
        """Associates a core network Connect peer with a device and optionally, with a link. If you specify a link, it
        must be associated with the specified device. You can only associate core network Connect peers that have been
        created on a core network Connect attachment on a core network.

        Args:
            global_network_id: The ID of your global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/connect-peer-associations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GlobalNetworksConnectPeerAssociationsRequest | GlobalNetworksConnectPeerAssociationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateConnectPeerResponse],
            error_mapper=associate_connect_peer_error_mapper,
            request_options=request_options,
        )

    def disassociate_connect_peer(
        self, global_network_id: str, connect_peer_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DisassociateConnectPeerResponse, DisassociateConnectPeerErrorBody]:
        """Disassociates a core network Connect peer from a device and a link.

        Args:
            global_network_id: The ID of the global network.
            connect_peer_id: The ID of the Connect peer to disassociate from a device.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/global-networks/{GlobalNetworkId}/connect-peer-associations/{ConnectPeerId}"
            ),
            path_params=[
                param[str]("GlobalNetworkId", global_network_id),
                param[str]("ConnectPeerId", connect_peer_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisassociateConnectPeerResponse],
            error_mapper=disassociate_connect_peer_error_mapper,
            request_options=request_options,
        )

    def get_connect_peer_associations(
        self,
        global_network_id: str,
        *,
        connect_peer_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConnectPeerAssociationsResponse, GetConnectPeerAssociationsErrorBody]:
        """Returns information about a core network Connect peer associations.

        Args:
            global_network_id: The ID of the global network.
            connect_peer_ids: The IDs of the Connect peers.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/connect-peer-associations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("connectPeerIds", connect_peer_ids),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConnectPeerAssociationsResponse],
            error_mapper=get_connect_peer_associations_error_mapper,
            request_options=request_options,
        )


class AsyncConnectPeerAssociationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_connect_peer(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksConnectPeerAssociationsRequest | GlobalNetworksConnectPeerAssociationsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateConnectPeerResponse, AssociateConnectPeerErrorBody]:
        """Associates a core network Connect peer with a device and optionally, with a link. If you specify a link, it
        must be associated with the specified device. You can only associate core network Connect peers that have been
        created on a core network Connect attachment on a core network.

        Args:
            global_network_id: The ID of your global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/connect-peer-associations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GlobalNetworksConnectPeerAssociationsRequest | GlobalNetworksConnectPeerAssociationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateConnectPeerResponse],
            error_mapper=associate_connect_peer_error_mapper,
            request_options=request_options,
        )

    async def disassociate_connect_peer(
        self, global_network_id: str, connect_peer_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DisassociateConnectPeerResponse, DisassociateConnectPeerErrorBody]:
        """Disassociates a core network Connect peer from a device and a link.

        Args:
            global_network_id: The ID of the global network.
            connect_peer_id: The ID of the Connect peer to disassociate from a device.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/global-networks/{GlobalNetworkId}/connect-peer-associations/{ConnectPeerId}"
            ),
            path_params=[
                param[str]("GlobalNetworkId", global_network_id),
                param[str]("ConnectPeerId", connect_peer_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisassociateConnectPeerResponse],
            error_mapper=disassociate_connect_peer_error_mapper,
            request_options=request_options,
        )

    async def get_connect_peer_associations(
        self,
        global_network_id: str,
        *,
        connect_peer_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConnectPeerAssociationsResponse, GetConnectPeerAssociationsErrorBody]:
        """Returns information about a core network Connect peer associations.

        Args:
            global_network_id: The ID of the global network.
            connect_peer_ids: The IDs of the Connect peers.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/connect-peer-associations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("connectPeerIds", connect_peer_ids),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConnectPeerAssociationsResponse],
            error_mapper=get_connect_peer_associations_error_mapper,
            request_options=request_options,
        )
