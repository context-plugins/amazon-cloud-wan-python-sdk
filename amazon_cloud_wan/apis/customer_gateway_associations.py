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
from ..errors.associate_customer_gateway_error import (
    AssociateCustomerGatewayErrorBody,
    associate_customer_gateway_error_mapper,
)
from ..errors.disassociate_customer_gateway_error import (
    DisassociateCustomerGatewayErrorBody,
    disassociate_customer_gateway_error_mapper,
)
from ..errors.get_customer_gateway_associations_error import (
    GetCustomerGatewayAssociationsErrorBody,
    get_customer_gateway_associations_error_mapper,
)
from ..models.associate_customer_gateway_response import AssociateCustomerGatewayResponse
from ..models.disassociate_customer_gateway_response import DisassociateCustomerGatewayResponse
from ..models.get_customer_gateway_associations_response import GetCustomerGatewayAssociationsResponse
from ..models.global_networks_customer_gateway_associations_request import (
    GlobalNetworksCustomerGatewayAssociationsRequest,
    GlobalNetworksCustomerGatewayAssociationsRequestDict,
)
from ..server.server import Server


class CustomerGatewayAssociations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CustomerGatewayAssociationsWithRawResponse(client, server, auth)

    def associate_customer_gateway(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksCustomerGatewayAssociationsRequest
            | GlobalNetworksCustomerGatewayAssociationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateCustomerGatewayResponse:
        """Associates a customer gateway with a device and optionally, with a link. If you specify a link, it must be
        associated with the specified device. You can only associate customer gateways that are connected to a VPN
        attachment on a transit gateway or core network registered in your global network. When you register a transit
        gateway or core network, customer gateways that are connected to the transit gateway are automatically included
        in the global network. To list customer gateways that are connected to a transit gateway, use the
        DescribeVpnConnections EC2 API and filter by transit-gateway-id. You cannot associate a customer gateway with
        more than one device and link.

        Args:
            global_network_id: The ID of the global network.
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
            self._with_raw_response.associate_customer_gateway(
                global_network_id, body=body, request_options=request_options
            ),
        )

    def disassociate_customer_gateway(
        self, global_network_id: str, customer_gateway_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DisassociateCustomerGatewayResponse:
        """Disassociates a customer gateway from a device and a link.

        Args:
            global_network_id: The ID of the global network.
            customer_gateway_arn: The Amazon Resource Name (ARN) of the customer gateway.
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
            self._with_raw_response.disassociate_customer_gateway(
                global_network_id, customer_gateway_arn, request_options=request_options
            ),
        )

    def get_customer_gateway_associations(
        self,
        global_network_id: str,
        *,
        customer_gateway_arns: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCustomerGatewayAssociationsResponse:
        """Gets the association information for customer gateways that are associated with devices and links in your
        global network.

        Args:
            global_network_id: The ID of the global network.
            customer_gateway_arns: One or more customer gateway Amazon Resource Names (ARNs). The maximum is 10.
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
            self._with_raw_response.get_customer_gateway_associations(
                global_network_id,
                customer_gateway_arns=customer_gateway_arns,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> CustomerGatewayAssociationsWithRawResponse:
        return self._with_raw_response


class AsyncCustomerGatewayAssociations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCustomerGatewayAssociationsWithRawResponse(client, server, auth)

    async def associate_customer_gateway(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksCustomerGatewayAssociationsRequest
            | GlobalNetworksCustomerGatewayAssociationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateCustomerGatewayResponse:
        """Associates a customer gateway with a device and optionally, with a link. If you specify a link, it must be
        associated with the specified device. You can only associate customer gateways that are connected to a VPN
        attachment on a transit gateway or core network registered in your global network. When you register a transit
        gateway or core network, customer gateways that are connected to the transit gateway are automatically included
        in the global network. To list customer gateways that are connected to a transit gateway, use the
        DescribeVpnConnections EC2 API and filter by transit-gateway-id. You cannot associate a customer gateway with
        more than one device and link.

        Args:
            global_network_id: The ID of the global network.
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
            await self._with_raw_response.associate_customer_gateway(
                global_network_id, body=body, request_options=request_options
            ),
        )

    async def disassociate_customer_gateway(
        self,
        global_network_id: str,
        customer_gateway_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisassociateCustomerGatewayResponse:
        """Disassociates a customer gateway from a device and a link.

        Args:
            global_network_id: The ID of the global network.
            customer_gateway_arn: The Amazon Resource Name (ARN) of the customer gateway.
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
            await self._with_raw_response.disassociate_customer_gateway(
                global_network_id, customer_gateway_arn, request_options=request_options
            ),
        )

    async def get_customer_gateway_associations(
        self,
        global_network_id: str,
        *,
        customer_gateway_arns: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCustomerGatewayAssociationsResponse:
        """Gets the association information for customer gateways that are associated with devices and links in your
        global network.

        Args:
            global_network_id: The ID of the global network.
            customer_gateway_arns: One or more customer gateway Amazon Resource Names (ARNs). The maximum is 10.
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
            await self._with_raw_response.get_customer_gateway_associations(
                global_network_id,
                customer_gateway_arns=customer_gateway_arns,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCustomerGatewayAssociationsWithRawResponse:
        return self._with_raw_response


class CustomerGatewayAssociationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_customer_gateway(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksCustomerGatewayAssociationsRequest
            | GlobalNetworksCustomerGatewayAssociationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateCustomerGatewayResponse, AssociateCustomerGatewayErrorBody]:
        """Associates a customer gateway with a device and optionally, with a link. If you specify a link, it must be
        associated with the specified device. You can only associate customer gateways that are connected to a VPN
        attachment on a transit gateway or core network registered in your global network. When you register a transit
        gateway or core network, customer gateways that are connected to the transit gateway are automatically included
        in the global network. To list customer gateways that are connected to a transit gateway, use the
        DescribeVpnConnections EC2 API and filter by transit-gateway-id. You cannot associate a customer gateway with
        more than one device and link.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/customer-gateway-associations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GlobalNetworksCustomerGatewayAssociationsRequest
                    | GlobalNetworksCustomerGatewayAssociationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateCustomerGatewayResponse],
            error_mapper=associate_customer_gateway_error_mapper,
            request_options=request_options,
        )

    def disassociate_customer_gateway(
        self, global_network_id: str, customer_gateway_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DisassociateCustomerGatewayResponse, DisassociateCustomerGatewayErrorBody]:
        """Disassociates a customer gateway from a device and a link.

        Args:
            global_network_id: The ID of the global network.
            customer_gateway_arn: The Amazon Resource Name (ARN) of the customer gateway.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/global-networks/{GlobalNetworkId}/customer-gateway-associations/{CustomerGatewayArn}"
            ),
            path_params=[
                param[str]("GlobalNetworkId", global_network_id),
                param[str]("CustomerGatewayArn", customer_gateway_arn),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisassociateCustomerGatewayResponse],
            error_mapper=disassociate_customer_gateway_error_mapper,
            request_options=request_options,
        )

    def get_customer_gateway_associations(
        self,
        global_network_id: str,
        *,
        customer_gateway_arns: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCustomerGatewayAssociationsResponse, GetCustomerGatewayAssociationsErrorBody]:
        """Gets the association information for customer gateways that are associated with devices and links in your
        global network.

        Args:
            global_network_id: The ID of the global network.
            customer_gateway_arns: One or more customer gateway Amazon Resource Names (ARNs). The maximum is 10.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/customer-gateway-associations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("customerGatewayArns", customer_gateway_arns),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCustomerGatewayAssociationsResponse],
            error_mapper=get_customer_gateway_associations_error_mapper,
            request_options=request_options,
        )


class AsyncCustomerGatewayAssociationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_customer_gateway(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksCustomerGatewayAssociationsRequest
            | GlobalNetworksCustomerGatewayAssociationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateCustomerGatewayResponse, AssociateCustomerGatewayErrorBody]:
        """Associates a customer gateway with a device and optionally, with a link. If you specify a link, it must be
        associated with the specified device. You can only associate customer gateways that are connected to a VPN
        attachment on a transit gateway or core network registered in your global network. When you register a transit
        gateway or core network, customer gateways that are connected to the transit gateway are automatically included
        in the global network. To list customer gateways that are connected to a transit gateway, use the
        DescribeVpnConnections EC2 API and filter by transit-gateway-id. You cannot associate a customer gateway with
        more than one device and link.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/customer-gateway-associations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GlobalNetworksCustomerGatewayAssociationsRequest
                    | GlobalNetworksCustomerGatewayAssociationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateCustomerGatewayResponse],
            error_mapper=associate_customer_gateway_error_mapper,
            request_options=request_options,
        )

    async def disassociate_customer_gateway(
        self,
        global_network_id: str,
        customer_gateway_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateCustomerGatewayResponse, DisassociateCustomerGatewayErrorBody]:
        """Disassociates a customer gateway from a device and a link.

        Args:
            global_network_id: The ID of the global network.
            customer_gateway_arn: The Amazon Resource Name (ARN) of the customer gateway.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/global-networks/{GlobalNetworkId}/customer-gateway-associations/{CustomerGatewayArn}"
            ),
            path_params=[
                param[str]("GlobalNetworkId", global_network_id),
                param[str]("CustomerGatewayArn", customer_gateway_arn),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisassociateCustomerGatewayResponse],
            error_mapper=disassociate_customer_gateway_error_mapper,
            request_options=request_options,
        )

    async def get_customer_gateway_associations(
        self,
        global_network_id: str,
        *,
        customer_gateway_arns: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCustomerGatewayAssociationsResponse, GetCustomerGatewayAssociationsErrorBody]:
        """Gets the association information for customer gateways that are associated with devices and links in your
        global network.

        Args:
            global_network_id: The ID of the global network.
            customer_gateway_arns: One or more customer gateway Amazon Resource Names (ARNs). The maximum is 10.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/customer-gateway-associations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("customerGatewayArns", customer_gateway_arns),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCustomerGatewayAssociationsResponse],
            error_mapper=get_customer_gateway_associations_error_mapper,
            request_options=request_options,
        )
