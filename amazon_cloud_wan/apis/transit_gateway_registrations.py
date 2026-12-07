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
from ..errors.deregister_transit_gateway_error import (
    DeregisterTransitGatewayErrorBody,
    deregister_transit_gateway_error_mapper,
)
from ..errors.get_transit_gateway_registrations_error import (
    GetTransitGatewayRegistrationsErrorBody,
    get_transit_gateway_registrations_error_mapper,
)
from ..errors.register_transit_gateway_error import (
    RegisterTransitGatewayErrorBody,
    register_transit_gateway_error_mapper,
)
from ..models.deregister_transit_gateway_response import DeregisterTransitGatewayResponse
from ..models.get_transit_gateway_registrations_response import GetTransitGatewayRegistrationsResponse
from ..models.global_networks_transit_gateway_registrations_request import (
    GlobalNetworksTransitGatewayRegistrationsRequest,
    GlobalNetworksTransitGatewayRegistrationsRequestDict,
)
from ..models.register_transit_gateway_response import RegisterTransitGatewayResponse
from ..server.server import Server


class TransitGatewayRegistrations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayRegistrationsWithRawResponse(client, server, auth)

    def deregister_transit_gateway(
        self, global_network_id: str, transit_gateway_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeregisterTransitGatewayResponse:
        """Deregisters a transit gateway from your global network. This action does not delete your transit gateway, or
        modify any of its attachments. This action removes any customer gateway associations.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_arn: The Amazon Resource Name (ARN) of the transit gateway.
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
            self._with_raw_response.deregister_transit_gateway(
                global_network_id, transit_gateway_arn, request_options=request_options
            ),
        )

    def get_transit_gateway_registrations(
        self,
        global_network_id: str,
        *,
        transit_gateway_arns: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetTransitGatewayRegistrationsResponse:
        """Gets information about the transit gateway registrations in a specified global network.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_arns: The Amazon Resource Names (ARNs) of one or more transit gateways. The maximum is 10.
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
            self._with_raw_response.get_transit_gateway_registrations(
                global_network_id,
                transit_gateway_arns=transit_gateway_arns,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def register_transit_gateway(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksTransitGatewayRegistrationsRequest
            | GlobalNetworksTransitGatewayRegistrationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterTransitGatewayResponse:
        """Registers a transit gateway in your global network. Not all Regions support transit gateways for global
        networks. For a list of the supported Regions, see Region Availability in the Amazon Web Services Transit
        Gateways for Global Networks User Guide. The transit gateway can be in any of the supported Amazon Web Services
        Regions, but it must be owned by the same Amazon Web Services account that owns the global network. You cannot
        register a transit gateway in more than one global network.

        Args:
            global_network_id: The ID of the global network.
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
            self._with_raw_response.register_transit_gateway(
                global_network_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TransitGatewayRegistrationsWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayRegistrations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayRegistrationsWithRawResponse(client, server, auth)

    async def deregister_transit_gateway(
        self,
        global_network_id: str,
        transit_gateway_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeregisterTransitGatewayResponse:
        """Deregisters a transit gateway from your global network. This action does not delete your transit gateway, or
        modify any of its attachments. This action removes any customer gateway associations.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_arn: The Amazon Resource Name (ARN) of the transit gateway.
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
            await self._with_raw_response.deregister_transit_gateway(
                global_network_id, transit_gateway_arn, request_options=request_options
            ),
        )

    async def get_transit_gateway_registrations(
        self,
        global_network_id: str,
        *,
        transit_gateway_arns: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetTransitGatewayRegistrationsResponse:
        """Gets information about the transit gateway registrations in a specified global network.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_arns: The Amazon Resource Names (ARNs) of one or more transit gateways. The maximum is 10.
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
            await self._with_raw_response.get_transit_gateway_registrations(
                global_network_id,
                transit_gateway_arns=transit_gateway_arns,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def register_transit_gateway(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksTransitGatewayRegistrationsRequest
            | GlobalNetworksTransitGatewayRegistrationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterTransitGatewayResponse:
        """Registers a transit gateway in your global network. Not all Regions support transit gateways for global
        networks. For a list of the supported Regions, see Region Availability in the Amazon Web Services Transit
        Gateways for Global Networks User Guide. The transit gateway can be in any of the supported Amazon Web Services
        Regions, but it must be owned by the same Amazon Web Services account that owns the global network. You cannot
        register a transit gateway in more than one global network.

        Args:
            global_network_id: The ID of the global network.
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
            await self._with_raw_response.register_transit_gateway(
                global_network_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayRegistrationsWithRawResponse:
        return self._with_raw_response


class TransitGatewayRegistrationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def deregister_transit_gateway(
        self, global_network_id: str, transit_gateway_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeregisterTransitGatewayResponse, DeregisterTransitGatewayErrorBody]:
        """Deregisters a transit gateway from your global network. This action does not delete your transit gateway, or
        modify any of its attachments. This action removes any customer gateway associations.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_arn: The Amazon Resource Name (ARN) of the transit gateway.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/global-networks/{GlobalNetworkId}/transit-gateway-registrations/{TransitGatewayArn}"
            ),
            path_params=[
                param[str]("GlobalNetworkId", global_network_id),
                param[str]("TransitGatewayArn", transit_gateway_arn),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeregisterTransitGatewayResponse],
            error_mapper=deregister_transit_gateway_error_mapper,
            request_options=request_options,
        )

    def get_transit_gateway_registrations(
        self,
        global_network_id: str,
        *,
        transit_gateway_arns: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTransitGatewayRegistrationsResponse, GetTransitGatewayRegistrationsErrorBody]:
        """Gets information about the transit gateway registrations in a specified global network.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_arns: The Amazon Resource Names (ARNs) of one or more transit gateways. The maximum is 10.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/transit-gateway-registrations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("transitGatewayArns", transit_gateway_arns),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTransitGatewayRegistrationsResponse],
            error_mapper=get_transit_gateway_registrations_error_mapper,
            request_options=request_options,
        )

    def register_transit_gateway(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksTransitGatewayRegistrationsRequest
            | GlobalNetworksTransitGatewayRegistrationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterTransitGatewayResponse, RegisterTransitGatewayErrorBody]:
        """Registers a transit gateway in your global network. Not all Regions support transit gateways for global
        networks. For a list of the supported Regions, see Region Availability in the Amazon Web Services Transit
        Gateways for Global Networks User Guide. The transit gateway can be in any of the supported Amazon Web Services
        Regions, but it must be owned by the same Amazon Web Services account that owns the global network. You cannot
        register a transit gateway in more than one global network.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/transit-gateway-registrations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GlobalNetworksTransitGatewayRegistrationsRequest
                    | GlobalNetworksTransitGatewayRegistrationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterTransitGatewayResponse],
            error_mapper=register_transit_gateway_error_mapper,
            request_options=request_options,
        )


class AsyncTransitGatewayRegistrationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def deregister_transit_gateway(
        self,
        global_network_id: str,
        transit_gateway_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeregisterTransitGatewayResponse, DeregisterTransitGatewayErrorBody]:
        """Deregisters a transit gateway from your global network. This action does not delete your transit gateway, or
        modify any of its attachments. This action removes any customer gateway associations.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_arn: The Amazon Resource Name (ARN) of the transit gateway.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/global-networks/{GlobalNetworkId}/transit-gateway-registrations/{TransitGatewayArn}"
            ),
            path_params=[
                param[str]("GlobalNetworkId", global_network_id),
                param[str]("TransitGatewayArn", transit_gateway_arn),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeregisterTransitGatewayResponse],
            error_mapper=deregister_transit_gateway_error_mapper,
            request_options=request_options,
        )

    async def get_transit_gateway_registrations(
        self,
        global_network_id: str,
        *,
        transit_gateway_arns: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTransitGatewayRegistrationsResponse, GetTransitGatewayRegistrationsErrorBody]:
        """Gets information about the transit gateway registrations in a specified global network.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_arns: The Amazon Resource Names (ARNs) of one or more transit gateways. The maximum is 10.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/transit-gateway-registrations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("transitGatewayArns", transit_gateway_arns),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTransitGatewayRegistrationsResponse],
            error_mapper=get_transit_gateway_registrations_error_mapper,
            request_options=request_options,
        )

    async def register_transit_gateway(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksTransitGatewayRegistrationsRequest
            | GlobalNetworksTransitGatewayRegistrationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterTransitGatewayResponse, RegisterTransitGatewayErrorBody]:
        """Registers a transit gateway in your global network. Not all Regions support transit gateways for global
        networks. For a list of the supported Regions, see Region Availability in the Amazon Web Services Transit
        Gateways for Global Networks User Guide. The transit gateway can be in any of the supported Amazon Web Services
        Regions, but it must be owned by the same Amazon Web Services account that owns the global network. You cannot
        register a transit gateway in more than one global network.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/transit-gateway-registrations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GlobalNetworksTransitGatewayRegistrationsRequest
                    | GlobalNetworksTransitGatewayRegistrationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterTransitGatewayResponse],
            error_mapper=register_transit_gateway_error_mapper,
            request_options=request_options,
        )
