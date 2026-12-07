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
from ..errors.create_global_network_error import CreateGlobalNetworkErrorBody, create_global_network_error_mapper
from ..errors.delete_global_network_error import DeleteGlobalNetworkErrorBody, delete_global_network_error_mapper
from ..errors.describe_global_networks_error import (
    DescribeGlobalNetworksErrorBody,
    describe_global_networks_error_mapper,
)
from ..errors.update_global_network_error import UpdateGlobalNetworkErrorBody, update_global_network_error_mapper
from ..models.create_global_network_response import CreateGlobalNetworkResponse
from ..models.delete_global_network_response import DeleteGlobalNetworkResponse
from ..models.describe_global_networks_response import DescribeGlobalNetworksResponse
from ..models.global_networks_request import GlobalNetworksRequest, GlobalNetworksRequestDict
from ..models.global_networks_request_update_global_network import (
    GlobalNetworksRequestUpdateGlobalNetwork,
    GlobalNetworksRequestUpdateGlobalNetworkDict,
)
from ..models.update_global_network_response import UpdateGlobalNetworkResponse
from ..server.server import Server


class GlobalNetworks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GlobalNetworksWithRawResponse(client, server, auth)

    def create_global_network(
        self,
        *,
        body: GlobalNetworksRequest | GlobalNetworksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGlobalNetworkResponse:
        """Creates a new, empty global network.

        Args:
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
        return unwrap(self._with_raw_response.create_global_network(body=body, request_options=request_options))

    def delete_global_network(
        self, global_network_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteGlobalNetworkResponse:
        """Deletes an existing global network. You must first delete all global network objects (devices, links, and
        sites), deregister all transit gateways, and delete any core networks.

        Args:
            global_network_id: The ID of the global network.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_global_network(global_network_id, request_options=request_options))

    def describe_global_networks(
        self,
        *,
        global_network_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeGlobalNetworksResponse:
        """Describes one or more global networks. By default, all global networks are described. To describe the objects
        in your global network, you must use the appropriate Get* action. For example, to list the transit gateways in
        your global network, use GetTransitGatewayRegistrations.

        Args:
            global_network_ids: The IDs of one or more global networks. The maximum is 10.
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
            self._with_raw_response.describe_global_networks(
                global_network_ids=global_network_ids,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_global_network(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksRequestUpdateGlobalNetwork | GlobalNetworksRequestUpdateGlobalNetworkDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateGlobalNetworkResponse:
        """Updates an existing global network. To remove information for any of the parameters, specify an empty string.

        Args:
            global_network_id: The ID of your global network.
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
            self._with_raw_response.update_global_network(global_network_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GlobalNetworksWithRawResponse:
        return self._with_raw_response


class AsyncGlobalNetworks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGlobalNetworksWithRawResponse(client, server, auth)

    async def create_global_network(
        self,
        *,
        body: GlobalNetworksRequest | GlobalNetworksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGlobalNetworkResponse:
        """Creates a new, empty global network.

        Args:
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
        return unwrap(await self._with_raw_response.create_global_network(body=body, request_options=request_options))

    async def delete_global_network(
        self, global_network_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteGlobalNetworkResponse:
        """Deletes an existing global network. You must first delete all global network objects (devices, links, and
        sites), deregister all transit gateways, and delete any core networks.

        Args:
            global_network_id: The ID of the global network.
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
            await self._with_raw_response.delete_global_network(global_network_id, request_options=request_options)
        )

    async def describe_global_networks(
        self,
        *,
        global_network_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeGlobalNetworksResponse:
        """Describes one or more global networks. By default, all global networks are described. To describe the objects
        in your global network, you must use the appropriate Get* action. For example, to list the transit gateways in
        your global network, use GetTransitGatewayRegistrations.

        Args:
            global_network_ids: The IDs of one or more global networks. The maximum is 10.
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
            await self._with_raw_response.describe_global_networks(
                global_network_ids=global_network_ids,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_global_network(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksRequestUpdateGlobalNetwork | GlobalNetworksRequestUpdateGlobalNetworkDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateGlobalNetworkResponse:
        """Updates an existing global network. To remove information for any of the parameters, specify an empty string.

        Args:
            global_network_id: The ID of your global network.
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
            await self._with_raw_response.update_global_network(
                global_network_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGlobalNetworksWithRawResponse:
        return self._with_raw_response


class GlobalNetworksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_global_network(
        self,
        *,
        body: GlobalNetworksRequest | GlobalNetworksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGlobalNetworkResponse, CreateGlobalNetworkErrorBody]:
        """Creates a new, empty global network.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksRequest | GlobalNetworksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGlobalNetworkResponse],
            error_mapper=create_global_network_error_mapper,
            request_options=request_options,
        )

    def delete_global_network(
        self, global_network_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteGlobalNetworkResponse, DeleteGlobalNetworkErrorBody]:
        """Deletes an existing global network. You must first delete all global network objects (devices, links, and
        sites), deregister all transit gateways, and delete any core networks.

        Args:
            global_network_id: The ID of the global network.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteGlobalNetworkResponse],
            error_mapper=delete_global_network_error_mapper,
            request_options=request_options,
        )

    def describe_global_networks(
        self,
        *,
        global_network_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeGlobalNetworksResponse, DescribeGlobalNetworksErrorBody]:
        """Describes one or more global networks. By default, all global networks are described. To describe the objects
        in your global network, you must use the appropriate Get* action. For example, to list the transit gateways in
        your global network, use GetTransitGatewayRegistrations.

        Args:
            global_network_ids: The IDs of one or more global networks. The maximum is 10.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks"),
            query_params=[
                param[list[str] | None]("globalNetworkIds", global_network_ids),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeGlobalNetworksResponse],
            error_mapper=describe_global_networks_error_mapper,
            request_options=request_options,
        )

    def update_global_network(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksRequestUpdateGlobalNetwork | GlobalNetworksRequestUpdateGlobalNetworkDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGlobalNetworkResponse, UpdateGlobalNetworkErrorBody]:
        """Updates an existing global network. To remove information for any of the parameters, specify an empty string.

        Args:
            global_network_id: The ID of your global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GlobalNetworksRequestUpdateGlobalNetwork | GlobalNetworksRequestUpdateGlobalNetworkDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateGlobalNetworkResponse],
            error_mapper=update_global_network_error_mapper,
            request_options=request_options,
        )


class AsyncGlobalNetworksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_global_network(
        self,
        *,
        body: GlobalNetworksRequest | GlobalNetworksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGlobalNetworkResponse, CreateGlobalNetworkErrorBody]:
        """Creates a new, empty global network.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksRequest | GlobalNetworksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGlobalNetworkResponse],
            error_mapper=create_global_network_error_mapper,
            request_options=request_options,
        )

    async def delete_global_network(
        self, global_network_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteGlobalNetworkResponse, DeleteGlobalNetworkErrorBody]:
        """Deletes an existing global network. You must first delete all global network objects (devices, links, and
        sites), deregister all transit gateways, and delete any core networks.

        Args:
            global_network_id: The ID of the global network.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteGlobalNetworkResponse],
            error_mapper=delete_global_network_error_mapper,
            request_options=request_options,
        )

    async def describe_global_networks(
        self,
        *,
        global_network_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeGlobalNetworksResponse, DescribeGlobalNetworksErrorBody]:
        """Describes one or more global networks. By default, all global networks are described. To describe the objects
        in your global network, you must use the appropriate Get* action. For example, to list the transit gateways in
        your global network, use GetTransitGatewayRegistrations.

        Args:
            global_network_ids: The IDs of one or more global networks. The maximum is 10.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks"),
            query_params=[
                param[list[str] | None]("globalNetworkIds", global_network_ids),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeGlobalNetworksResponse],
            error_mapper=describe_global_networks_error_mapper,
            request_options=request_options,
        )

    async def update_global_network(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksRequestUpdateGlobalNetwork | GlobalNetworksRequestUpdateGlobalNetworkDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGlobalNetworkResponse, UpdateGlobalNetworkErrorBody]:
        """Updates an existing global network. To remove information for any of the parameters, specify an empty string.

        Args:
            global_network_id: The ID of your global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GlobalNetworksRequestUpdateGlobalNetwork | GlobalNetworksRequestUpdateGlobalNetworkDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateGlobalNetworkResponse],
            error_mapper=update_global_network_error_mapper,
            request_options=request_options,
        )
