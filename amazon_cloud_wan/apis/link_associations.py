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
from ..errors.associate_link_error import AssociateLinkErrorBody, associate_link_error_mapper
from ..errors.disassociate_link_error import DisassociateLinkErrorBody, disassociate_link_error_mapper
from ..errors.get_link_associations_error import GetLinkAssociationsErrorBody, get_link_associations_error_mapper
from ..models.associate_link_response import AssociateLinkResponse
from ..models.disassociate_link_response import DisassociateLinkResponse
from ..models.get_link_associations_response import GetLinkAssociationsResponse
from ..models.global_networks_link_associations_request import (
    GlobalNetworksLinkAssociationsRequest,
    GlobalNetworksLinkAssociationsRequestDict,
)
from ..server.server import Server


class LinkAssociations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LinkAssociationsWithRawResponse(client, server, auth)

    def associate_link(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksLinkAssociationsRequest | GlobalNetworksLinkAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateLinkResponse:
        """Associates a link to a device. A device can be associated to multiple links and a link can be associated to
        multiple devices. The device and link must be in the same global network and the same site.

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
            self._with_raw_response.associate_link(global_network_id, body=body, request_options=request_options)
        )

    def disassociate_link(
        self,
        global_network_id: str,
        device_id: str,
        link_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DisassociateLinkResponse:
        """Disassociates an existing device from a link. You must first disassociate any customer gateways that are
        associated with the link.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
            link_id: The ID of the link.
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
            self._with_raw_response.disassociate_link(
                global_network_id, device_id, link_id, request_options=request_options
            ),
        )

    def get_link_associations(
        self,
        global_network_id: str,
        *,
        device_id: str | None = None,
        link_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetLinkAssociationsResponse:
        """Gets the link associations for a device or a link. Either the device ID or the link ID must be specified.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
            link_id: The ID of the link.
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
            self._with_raw_response.get_link_associations(
                global_network_id,
                device_id=device_id,
                link_id=link_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> LinkAssociationsWithRawResponse:
        return self._with_raw_response


class AsyncLinkAssociations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLinkAssociationsWithRawResponse(client, server, auth)

    async def associate_link(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksLinkAssociationsRequest | GlobalNetworksLinkAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateLinkResponse:
        """Associates a link to a device. A device can be associated to multiple links and a link can be associated to
        multiple devices. The device and link must be in the same global network and the same site.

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
            await self._with_raw_response.associate_link(global_network_id, body=body, request_options=request_options)
        )

    async def disassociate_link(
        self,
        global_network_id: str,
        device_id: str,
        link_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisassociateLinkResponse:
        """Disassociates an existing device from a link. You must first disassociate any customer gateways that are
        associated with the link.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
            link_id: The ID of the link.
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
            await self._with_raw_response.disassociate_link(
                global_network_id, device_id, link_id, request_options=request_options
            ),
        )

    async def get_link_associations(
        self,
        global_network_id: str,
        *,
        device_id: str | None = None,
        link_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetLinkAssociationsResponse:
        """Gets the link associations for a device or a link. Either the device ID or the link ID must be specified.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
            link_id: The ID of the link.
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
            await self._with_raw_response.get_link_associations(
                global_network_id,
                device_id=device_id,
                link_id=link_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLinkAssociationsWithRawResponse:
        return self._with_raw_response


class LinkAssociationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_link(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksLinkAssociationsRequest | GlobalNetworksLinkAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateLinkResponse, AssociateLinkErrorBody]:
        """Associates a link to a device. A device can be associated to multiple links and a link can be associated to
        multiple devices. The device and link must be in the same global network and the same site.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/link-associations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksLinkAssociationsRequest | GlobalNetworksLinkAssociationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateLinkResponse],
            error_mapper=associate_link_error_mapper,
            request_options=request_options,
        )

    def disassociate_link(
        self,
        global_network_id: str,
        device_id: str,
        link_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateLinkResponse, DisassociateLinkErrorBody]:
        """Disassociates an existing device from a link. You must first disassociate any customer gateways that are
        associated with the link.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
            link_id: The ID of the link.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/link-associations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[param[str]("deviceId", device_id), param[str]("linkId", link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisassociateLinkResponse],
            error_mapper=disassociate_link_error_mapper,
            request_options=request_options,
        )

    def get_link_associations(
        self,
        global_network_id: str,
        *,
        device_id: str | None = None,
        link_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLinkAssociationsResponse, GetLinkAssociationsErrorBody]:
        """Gets the link associations for a device or a link. Either the device ID or the link ID must be specified.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
            link_id: The ID of the link.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/link-associations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[str | None]("deviceId", device_id),
                param[str | None]("linkId", link_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLinkAssociationsResponse],
            error_mapper=get_link_associations_error_mapper,
            request_options=request_options,
        )


class AsyncLinkAssociationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_link(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksLinkAssociationsRequest | GlobalNetworksLinkAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateLinkResponse, AssociateLinkErrorBody]:
        """Associates a link to a device. A device can be associated to multiple links and a link can be associated to
        multiple devices. The device and link must be in the same global network and the same site.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/link-associations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksLinkAssociationsRequest | GlobalNetworksLinkAssociationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateLinkResponse],
            error_mapper=associate_link_error_mapper,
            request_options=request_options,
        )

    async def disassociate_link(
        self,
        global_network_id: str,
        device_id: str,
        link_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateLinkResponse, DisassociateLinkErrorBody]:
        """Disassociates an existing device from a link. You must first disassociate any customer gateways that are
        associated with the link.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
            link_id: The ID of the link.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/link-associations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[param[str]("deviceId", device_id), param[str]("linkId", link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisassociateLinkResponse],
            error_mapper=disassociate_link_error_mapper,
            request_options=request_options,
        )

    async def get_link_associations(
        self,
        global_network_id: str,
        *,
        device_id: str | None = None,
        link_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLinkAssociationsResponse, GetLinkAssociationsErrorBody]:
        """Gets the link associations for a device or a link. Either the device ID or the link ID must be specified.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
            link_id: The ID of the link.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/link-associations"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[str | None]("deviceId", device_id),
                param[str | None]("linkId", link_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLinkAssociationsResponse],
            error_mapper=get_link_associations_error_mapper,
            request_options=request_options,
        )
