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
from ..errors.create_connection_error import CreateConnectionErrorBody, create_connection_error_mapper
from ..errors.delete_connection_error import DeleteConnectionErrorBody, delete_connection_error_mapper
from ..errors.get_connections_error import GetConnectionsErrorBody, get_connections_error_mapper
from ..errors.update_connection_error import UpdateConnectionErrorBody, update_connection_error_mapper
from ..models.create_connection_response import CreateConnectionResponse
from ..models.delete_connection_response import DeleteConnectionResponse
from ..models.get_connections_response import GetConnectionsResponse
from ..models.global_networks_connections_request import (
    GlobalNetworksConnectionsRequest,
    GlobalNetworksConnectionsRequestDict,
)
from ..models.global_networks_connections_request_update_connection import (
    GlobalNetworksConnectionsRequestUpdateConnection,
    GlobalNetworksConnectionsRequestUpdateConnectionDict,
)
from ..models.update_connection_response import UpdateConnectionResponse
from ..server.server import Server


class Connections:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConnectionsWithRawResponse(client, server, auth)

    def create_connection(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksConnectionsRequest | GlobalNetworksConnectionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConnectionResponse:
        """Creates a connection between two devices. The devices can be a physical or virtual appliance that connects to
        a third-party appliance in a VPC, or a physical appliance that connects to another physical appliance in an
        on-premises network.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_connection(global_network_id, body=body, request_options=request_options)
        )

    def delete_connection(
        self, global_network_id: str, connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteConnectionResponse:
        """Deletes the specified connection in your global network.

        Args:
            global_network_id: The ID of the global network.
            connection_id: The ID of the connection.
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
            self._with_raw_response.delete_connection(global_network_id, connection_id, request_options=request_options)
        )

    def get_connections(
        self,
        global_network_id: str,
        *,
        connection_ids: list[str] | None = None,
        device_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetConnectionsResponse:
        """Gets information about one or more of your connections in a global network.

        Args:
            global_network_id: The ID of the global network.
            connection_ids: One or more connection IDs.
            device_id: The ID of the device.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_connections(
                global_network_id,
                connection_ids=connection_ids,
                device_id=device_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_connection(
        self,
        global_network_id: str,
        connection_id: str,
        *,
        body: (
            GlobalNetworksConnectionsRequestUpdateConnection
            | GlobalNetworksConnectionsRequestUpdateConnectionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateConnectionResponse:
        """Updates the information for an existing connection. To remove information for any of the parameters, specify
        an empty string.

        Args:
            global_network_id: The ID of the global network.
            connection_id: The ID of the connection.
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
            self._with_raw_response.update_connection(
                global_network_id, connection_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ConnectionsWithRawResponse:
        return self._with_raw_response


class AsyncConnections:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConnectionsWithRawResponse(client, server, auth)

    async def create_connection(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksConnectionsRequest | GlobalNetworksConnectionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConnectionResponse:
        """Creates a connection between two devices. The devices can be a physical or virtual appliance that connects to
        a third-party appliance in a VPC, or a physical appliance that connects to another physical appliance in an
        on-premises network.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_connection(
                global_network_id, body=body, request_options=request_options
            ),
        )

    async def delete_connection(
        self, global_network_id: str, connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteConnectionResponse:
        """Deletes the specified connection in your global network.

        Args:
            global_network_id: The ID of the global network.
            connection_id: The ID of the connection.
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
            await self._with_raw_response.delete_connection(
                global_network_id, connection_id, request_options=request_options
            ),
        )

    async def get_connections(
        self,
        global_network_id: str,
        *,
        connection_ids: list[str] | None = None,
        device_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetConnectionsResponse:
        """Gets information about one or more of your connections in a global network.

        Args:
            global_network_id: The ID of the global network.
            connection_ids: One or more connection IDs.
            device_id: The ID of the device.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_connections(
                global_network_id,
                connection_ids=connection_ids,
                device_id=device_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_connection(
        self,
        global_network_id: str,
        connection_id: str,
        *,
        body: (
            GlobalNetworksConnectionsRequestUpdateConnection
            | GlobalNetworksConnectionsRequestUpdateConnectionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateConnectionResponse:
        """Updates the information for an existing connection. To remove information for any of the parameters, specify
        an empty string.

        Args:
            global_network_id: The ID of the global network.
            connection_id: The ID of the connection.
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
            await self._with_raw_response.update_connection(
                global_network_id, connection_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConnectionsWithRawResponse:
        return self._with_raw_response


class ConnectionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_connection(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksConnectionsRequest | GlobalNetworksConnectionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectionResponse, CreateConnectionErrorBody]:
        """Creates a connection between two devices. The devices can be a physical or virtual appliance that connects to
        a third-party appliance in a VPC, or a physical appliance that connects to another physical appliance in an
        on-premises network.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/connections"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksConnectionsRequest | GlobalNetworksConnectionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConnectionResponse],
            error_mapper=create_connection_error_mapper,
            request_options=request_options,
        )

    def delete_connection(
        self, global_network_id: str, connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteConnectionResponse, DeleteConnectionErrorBody]:
        """Deletes the specified connection in your global network.

        Args:
            global_network_id: The ID of the global network.
            connection_id: The ID of the connection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/connections/{ConnectionId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteConnectionResponse],
            error_mapper=delete_connection_error_mapper,
            request_options=request_options,
        )

    def get_connections(
        self,
        global_network_id: str,
        *,
        connection_ids: list[str] | None = None,
        device_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConnectionsResponse, GetConnectionsErrorBody]:
        """Gets information about one or more of your connections in a global network.

        Args:
            global_network_id: The ID of the global network.
            connection_ids: One or more connection IDs.
            device_id: The ID of the device.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/connections"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("connectionIds", connection_ids),
                param[str | None]("deviceId", device_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConnectionsResponse],
            error_mapper=get_connections_error_mapper,
            request_options=request_options,
        )

    def update_connection(
        self,
        global_network_id: str,
        connection_id: str,
        *,
        body: (
            GlobalNetworksConnectionsRequestUpdateConnection
            | GlobalNetworksConnectionsRequestUpdateConnectionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConnectionResponse, UpdateConnectionErrorBody]:
        """Updates the information for an existing connection. To remove information for any of the parameters, specify
        an empty string.

        Args:
            global_network_id: The ID of the global network.
            connection_id: The ID of the connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/connections/{ConnectionId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GlobalNetworksConnectionsRequestUpdateConnection
                    | GlobalNetworksConnectionsRequestUpdateConnectionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateConnectionResponse],
            error_mapper=update_connection_error_mapper,
            request_options=request_options,
        )


class AsyncConnectionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_connection(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksConnectionsRequest | GlobalNetworksConnectionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectionResponse, CreateConnectionErrorBody]:
        """Creates a connection between two devices. The devices can be a physical or virtual appliance that connects to
        a third-party appliance in a VPC, or a physical appliance that connects to another physical appliance in an
        on-premises network.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/connections"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksConnectionsRequest | GlobalNetworksConnectionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConnectionResponse],
            error_mapper=create_connection_error_mapper,
            request_options=request_options,
        )

    async def delete_connection(
        self, global_network_id: str, connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteConnectionResponse, DeleteConnectionErrorBody]:
        """Deletes the specified connection in your global network.

        Args:
            global_network_id: The ID of the global network.
            connection_id: The ID of the connection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/connections/{ConnectionId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteConnectionResponse],
            error_mapper=delete_connection_error_mapper,
            request_options=request_options,
        )

    async def get_connections(
        self,
        global_network_id: str,
        *,
        connection_ids: list[str] | None = None,
        device_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConnectionsResponse, GetConnectionsErrorBody]:
        """Gets information about one or more of your connections in a global network.

        Args:
            global_network_id: The ID of the global network.
            connection_ids: One or more connection IDs.
            device_id: The ID of the device.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/connections"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("connectionIds", connection_ids),
                param[str | None]("deviceId", device_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConnectionsResponse],
            error_mapper=get_connections_error_mapper,
            request_options=request_options,
        )

    async def update_connection(
        self,
        global_network_id: str,
        connection_id: str,
        *,
        body: (
            GlobalNetworksConnectionsRequestUpdateConnection
            | GlobalNetworksConnectionsRequestUpdateConnectionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConnectionResponse, UpdateConnectionErrorBody]:
        """Updates the information for an existing connection. To remove information for any of the parameters, specify
        an empty string.

        Args:
            global_network_id: The ID of the global network.
            connection_id: The ID of the connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/connections/{ConnectionId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GlobalNetworksConnectionsRequestUpdateConnection
                    | GlobalNetworksConnectionsRequestUpdateConnectionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateConnectionResponse],
            error_mapper=update_connection_error_mapper,
            request_options=request_options,
        )
