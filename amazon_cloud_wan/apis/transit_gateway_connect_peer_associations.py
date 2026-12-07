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
from ..errors.associate_transit_gateway_connect_peer_error import (
    AssociateTransitGatewayConnectPeerErrorBody,
    associate_transit_gateway_connect_peer_error_mapper,
)
from ..errors.disassociate_transit_gateway_connect_peer_error import (
    DisassociateTransitGatewayConnectPeerErrorBody,
    disassociate_transit_gateway_connect_peer_error_mapper,
)
from ..errors.get_transit_gateway_connect_peer_associations_error import (
    GetTransitGatewayConnectPeerAssociationsErrorBody,
    get_transit_gateway_connect_peer_associations_error_mapper,
)
from ..models.associate_transit_gateway_connect_peer_response import AssociateTransitGatewayConnectPeerResponse
from ..models.disassociate_transit_gateway_connect_peer_response import DisassociateTransitGatewayConnectPeerResponse
from ..models.get_transit_gateway_connect_peer_associations_response import (
    GetTransitGatewayConnectPeerAssociationsResponse,
)
from ..models.global_networks_transit_gateway_connect_peer_associations_request import (
    GlobalNetworksTransitGatewayConnectPeerAssociationsRequest,
    GlobalNetworksTransitGatewayConnectPeerAssociationsRequestDict,
)
from ..server.server import Server


class TransitGatewayConnectPeerAssociations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayConnectPeerAssociationsWithRawResponse(client, server, auth)

    def associate_transit_gateway_connect_peer(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksTransitGatewayConnectPeerAssociationsRequest
            | GlobalNetworksTransitGatewayConnectPeerAssociationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateTransitGatewayConnectPeerResponse:
        """Associates a transit gateway Connect peer with a device, and optionally, with a link. If you specify a link,
        it must be associated with the specified device. You can only associate transit gateway Connect peers that have
        been created on a transit gateway that's registered in your global network. You cannot associate a transit
        gateway Connect peer with more than one device and link.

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
            self._with_raw_response.associate_transit_gateway_connect_peer(
                global_network_id, body=body, request_options=request_options
            ),
        )

    def disassociate_transit_gateway_connect_peer(
        self,
        global_network_id: str,
        transit_gateway_connect_peer_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DisassociateTransitGatewayConnectPeerResponse:
        """Disassociates a transit gateway Connect peer from a device and link.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_connect_peer_arn: The Amazon Resource Name (ARN) of the transit gateway Connect peer.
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
            self._with_raw_response.disassociate_transit_gateway_connect_peer(
                global_network_id, transit_gateway_connect_peer_arn, request_options=request_options
            ),
        )

    def get_transit_gateway_connect_peer_associations(
        self,
        global_network_id: str,
        *,
        transit_gateway_connect_peer_arns: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetTransitGatewayConnectPeerAssociationsResponse:
        """Gets information about one or more of your transit gateway Connect peer associations in a global network.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_connect_peer_arns: One or more transit gateway Connect peer Amazon Resource Names (ARNs).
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
            self._with_raw_response.get_transit_gateway_connect_peer_associations(
                global_network_id,
                transit_gateway_connect_peer_arns=transit_gateway_connect_peer_arns,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> TransitGatewayConnectPeerAssociationsWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayConnectPeerAssociations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayConnectPeerAssociationsWithRawResponse(client, server, auth)

    async def associate_transit_gateway_connect_peer(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksTransitGatewayConnectPeerAssociationsRequest
            | GlobalNetworksTransitGatewayConnectPeerAssociationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateTransitGatewayConnectPeerResponse:
        """Associates a transit gateway Connect peer with a device, and optionally, with a link. If you specify a link,
        it must be associated with the specified device. You can only associate transit gateway Connect peers that have
        been created on a transit gateway that's registered in your global network. You cannot associate a transit
        gateway Connect peer with more than one device and link.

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
            await self._with_raw_response.associate_transit_gateway_connect_peer(
                global_network_id, body=body, request_options=request_options
            ),
        )

    async def disassociate_transit_gateway_connect_peer(
        self,
        global_network_id: str,
        transit_gateway_connect_peer_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisassociateTransitGatewayConnectPeerResponse:
        """Disassociates a transit gateway Connect peer from a device and link.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_connect_peer_arn: The Amazon Resource Name (ARN) of the transit gateway Connect peer.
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
            await self._with_raw_response.disassociate_transit_gateway_connect_peer(
                global_network_id, transit_gateway_connect_peer_arn, request_options=request_options
            ),
        )

    async def get_transit_gateway_connect_peer_associations(
        self,
        global_network_id: str,
        *,
        transit_gateway_connect_peer_arns: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetTransitGatewayConnectPeerAssociationsResponse:
        """Gets information about one or more of your transit gateway Connect peer associations in a global network.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_connect_peer_arns: One or more transit gateway Connect peer Amazon Resource Names (ARNs).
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
            await self._with_raw_response.get_transit_gateway_connect_peer_associations(
                global_network_id,
                transit_gateway_connect_peer_arns=transit_gateway_connect_peer_arns,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayConnectPeerAssociationsWithRawResponse:
        return self._with_raw_response


class TransitGatewayConnectPeerAssociationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_transit_gateway_connect_peer(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksTransitGatewayConnectPeerAssociationsRequest
            | GlobalNetworksTransitGatewayConnectPeerAssociationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateTransitGatewayConnectPeerResponse, AssociateTransitGatewayConnectPeerErrorBody]:
        """Associates a transit gateway Connect peer with a device, and optionally, with a link. If you specify a link,
        it must be associated with the specified device. You can only associate transit gateway Connect peers that have
        been created on a transit gateway that's registered in your global network. You cannot associate a transit
        gateway Connect peer with more than one device and link.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/global-networks/{GlobalNetworkId}/transit-gateway-connect-peer-associations"
            ),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GlobalNetworksTransitGatewayConnectPeerAssociationsRequest
                    | GlobalNetworksTransitGatewayConnectPeerAssociationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateTransitGatewayConnectPeerResponse],
            error_mapper=associate_transit_gateway_connect_peer_error_mapper,
            request_options=request_options,
        )

    def disassociate_transit_gateway_connect_peer(
        self,
        global_network_id: str,
        transit_gateway_connect_peer_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateTransitGatewayConnectPeerResponse, DisassociateTransitGatewayConnectPeerErrorBody]:
        """Disassociates a transit gateway Connect peer from a device and link.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_connect_peer_arn: The Amazon Resource Name (ARN) of the transit gateway Connect peer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/global-networks/{GlobalNetworkId}/transit-gateway-connect-peer-associations/{TransitGatewayConnectPeerArn}",
            ),
            path_params=[
                param[str]("GlobalNetworkId", global_network_id),
                param[str]("TransitGatewayConnectPeerArn", transit_gateway_connect_peer_arn),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisassociateTransitGatewayConnectPeerResponse],
            error_mapper=disassociate_transit_gateway_connect_peer_error_mapper,
            request_options=request_options,
        )

    def get_transit_gateway_connect_peer_associations(
        self,
        global_network_id: str,
        *,
        transit_gateway_connect_peer_arns: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTransitGatewayConnectPeerAssociationsResponse, GetTransitGatewayConnectPeerAssociationsErrorBody]:
        """Gets information about one or more of your transit gateway Connect peer associations in a global network.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_connect_peer_arns: One or more transit gateway Connect peer Amazon Resource Names (ARNs).
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/global-networks/{GlobalNetworkId}/transit-gateway-connect-peer-associations"
            ),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("transitGatewayConnectPeerArns", transit_gateway_connect_peer_arns),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTransitGatewayConnectPeerAssociationsResponse],
            error_mapper=get_transit_gateway_connect_peer_associations_error_mapper,
            request_options=request_options,
        )


class AsyncTransitGatewayConnectPeerAssociationsWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def associate_transit_gateway_connect_peer(
        self,
        global_network_id: str,
        *,
        body: (
            GlobalNetworksTransitGatewayConnectPeerAssociationsRequest
            | GlobalNetworksTransitGatewayConnectPeerAssociationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateTransitGatewayConnectPeerResponse, AssociateTransitGatewayConnectPeerErrorBody]:
        """Associates a transit gateway Connect peer with a device, and optionally, with a link. If you specify a link,
        it must be associated with the specified device. You can only associate transit gateway Connect peers that have
        been created on a transit gateway that's registered in your global network. You cannot associate a transit
        gateway Connect peer with more than one device and link.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/global-networks/{GlobalNetworkId}/transit-gateway-connect-peer-associations"
            ),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GlobalNetworksTransitGatewayConnectPeerAssociationsRequest
                    | GlobalNetworksTransitGatewayConnectPeerAssociationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateTransitGatewayConnectPeerResponse],
            error_mapper=associate_transit_gateway_connect_peer_error_mapper,
            request_options=request_options,
        )

    async def disassociate_transit_gateway_connect_peer(
        self,
        global_network_id: str,
        transit_gateway_connect_peer_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateTransitGatewayConnectPeerResponse, DisassociateTransitGatewayConnectPeerErrorBody]:
        """Disassociates a transit gateway Connect peer from a device and link.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_connect_peer_arn: The Amazon Resource Name (ARN) of the transit gateway Connect peer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/global-networks/{GlobalNetworkId}/transit-gateway-connect-peer-associations/{TransitGatewayConnectPeerArn}",
            ),
            path_params=[
                param[str]("GlobalNetworkId", global_network_id),
                param[str]("TransitGatewayConnectPeerArn", transit_gateway_connect_peer_arn),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisassociateTransitGatewayConnectPeerResponse],
            error_mapper=disassociate_transit_gateway_connect_peer_error_mapper,
            request_options=request_options,
        )

    async def get_transit_gateway_connect_peer_associations(
        self,
        global_network_id: str,
        *,
        transit_gateway_connect_peer_arns: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTransitGatewayConnectPeerAssociationsResponse, GetTransitGatewayConnectPeerAssociationsErrorBody]:
        """Gets information about one or more of your transit gateway Connect peer associations in a global network.

        Args:
            global_network_id: The ID of the global network.
            transit_gateway_connect_peer_arns: One or more transit gateway Connect peer Amazon Resource Names (ARNs).
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/global-networks/{GlobalNetworkId}/transit-gateway-connect-peer-associations"
            ),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("transitGatewayConnectPeerArns", transit_gateway_connect_peer_arns),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTransitGatewayConnectPeerAssociationsResponse],
            error_mapper=get_transit_gateway_connect_peer_associations_error_mapper,
            request_options=request_options,
        )
