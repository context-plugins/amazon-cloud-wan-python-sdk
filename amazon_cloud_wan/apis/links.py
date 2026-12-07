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
from ..errors.create_link_error import CreateLinkErrorBody, create_link_error_mapper
from ..errors.delete_link_error import DeleteLinkErrorBody, delete_link_error_mapper
from ..errors.get_links_error import GetLinksErrorBody, get_links_error_mapper
from ..errors.update_link_error import UpdateLinkErrorBody, update_link_error_mapper
from ..models.create_link_response import CreateLinkResponse
from ..models.delete_link_response import DeleteLinkResponse
from ..models.get_links_response import GetLinksResponse
from ..models.global_networks_links_request import GlobalNetworksLinksRequest, GlobalNetworksLinksRequestDict
from ..models.global_networks_links_request_update_link import (
    GlobalNetworksLinksRequestUpdateLink,
    GlobalNetworksLinksRequestUpdateLinkDict,
)
from ..models.update_link_response import UpdateLinkResponse
from ..server.server import Server


class Links:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LinksWithRawResponse(client, server, auth)

    def create_link(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksLinksRequest | GlobalNetworksLinksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateLinkResponse:
        """Creates a new link for a specified site.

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
            self._with_raw_response.create_link(global_network_id, body=body, request_options=request_options)
        )

    def delete_link(
        self, global_network_id: str, link_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteLinkResponse:
        """Deletes an existing link. You must first disassociate the link from any devices and customer gateways.

        Args:
            global_network_id: The ID of the global network.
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
        return unwrap(self._with_raw_response.delete_link(global_network_id, link_id, request_options=request_options))

    def get_links(
        self,
        global_network_id: str,
        *,
        link_ids: list[str] | None = None,
        site_id: str | None = None,
        type_: str | None = None,
        provider: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetLinksResponse:
        """Gets information about one or more links in a specified global network. If you specify the site ID, you
        cannot specify the type or provider in the same request. You can specify the type and provider in the same
        request.

        Args:
            global_network_id: The ID of the global network.
            link_ids: One or more link IDs. The maximum is 10.
            site_id: The ID of the site.
            type_: The link type.
            provider: The link provider.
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
            self._with_raw_response.get_links(
                global_network_id,
                link_ids=link_ids,
                site_id=site_id,
                type_=type_,
                provider=provider,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_link(
        self,
        global_network_id: str,
        link_id: str,
        *,
        body: GlobalNetworksLinksRequestUpdateLink | GlobalNetworksLinksRequestUpdateLinkDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateLinkResponse:
        """Updates the details for an existing link. To remove information for any of the parameters, specify an empty
        string.

        Args:
            global_network_id: The ID of the global network.
            link_id: The ID of the link.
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
            self._with_raw_response.update_link(global_network_id, link_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LinksWithRawResponse:
        return self._with_raw_response


class AsyncLinks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLinksWithRawResponse(client, server, auth)

    async def create_link(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksLinksRequest | GlobalNetworksLinksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateLinkResponse:
        """Creates a new link for a specified site.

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
            await self._with_raw_response.create_link(global_network_id, body=body, request_options=request_options)
        )

    async def delete_link(
        self, global_network_id: str, link_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteLinkResponse:
        """Deletes an existing link. You must first disassociate the link from any devices and customer gateways.

        Args:
            global_network_id: The ID of the global network.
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
            await self._with_raw_response.delete_link(global_network_id, link_id, request_options=request_options)
        )

    async def get_links(
        self,
        global_network_id: str,
        *,
        link_ids: list[str] | None = None,
        site_id: str | None = None,
        type_: str | None = None,
        provider: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetLinksResponse:
        """Gets information about one or more links in a specified global network. If you specify the site ID, you
        cannot specify the type or provider in the same request. You can specify the type and provider in the same
        request.

        Args:
            global_network_id: The ID of the global network.
            link_ids: One or more link IDs. The maximum is 10.
            site_id: The ID of the site.
            type_: The link type.
            provider: The link provider.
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
            await self._with_raw_response.get_links(
                global_network_id,
                link_ids=link_ids,
                site_id=site_id,
                type_=type_,
                provider=provider,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_link(
        self,
        global_network_id: str,
        link_id: str,
        *,
        body: GlobalNetworksLinksRequestUpdateLink | GlobalNetworksLinksRequestUpdateLinkDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateLinkResponse:
        """Updates the details for an existing link. To remove information for any of the parameters, specify an empty
        string.

        Args:
            global_network_id: The ID of the global network.
            link_id: The ID of the link.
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
            await self._with_raw_response.update_link(
                global_network_id, link_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLinksWithRawResponse:
        return self._with_raw_response


class LinksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_link(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksLinksRequest | GlobalNetworksLinksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLinkResponse, CreateLinkErrorBody]:
        """Creates a new link for a specified site.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/links"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksLinksRequest | GlobalNetworksLinksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateLinkResponse],
            error_mapper=create_link_error_mapper,
            request_options=request_options,
        )

    def delete_link(
        self, global_network_id: str, link_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteLinkResponse, DeleteLinkErrorBody]:
        """Deletes an existing link. You must first disassociate the link from any devices and customer gateways.

        Args:
            global_network_id: The ID of the global network.
            link_id: The ID of the link.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/links/{LinkId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("LinkId", link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteLinkResponse],
            error_mapper=delete_link_error_mapper,
            request_options=request_options,
        )

    def get_links(
        self,
        global_network_id: str,
        *,
        link_ids: list[str] | None = None,
        site_id: str | None = None,
        type_: str | None = None,
        provider: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLinksResponse, GetLinksErrorBody]:
        """Gets information about one or more links in a specified global network. If you specify the site ID, you
        cannot specify the type or provider in the same request. You can specify the type and provider in the same
        request.

        Args:
            global_network_id: The ID of the global network.
            link_ids: One or more link IDs. The maximum is 10.
            site_id: The ID of the site.
            type_: The link type.
            provider: The link provider.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/links"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("linkIds", link_ids),
                param[str | None]("siteId", site_id),
                param[str | None]("type", type_),
                param[str | None]("provider", provider),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLinksResponse],
            error_mapper=get_links_error_mapper,
            request_options=request_options,
        )

    def update_link(
        self,
        global_network_id: str,
        link_id: str,
        *,
        body: GlobalNetworksLinksRequestUpdateLink | GlobalNetworksLinksRequestUpdateLinkDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateLinkResponse, UpdateLinkErrorBody]:
        """Updates the details for an existing link. To remove information for any of the parameters, specify an empty
        string.

        Args:
            global_network_id: The ID of the global network.
            link_id: The ID of the link.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/links/{LinkId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("LinkId", link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksLinksRequestUpdateLink | GlobalNetworksLinksRequestUpdateLinkDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateLinkResponse],
            error_mapper=update_link_error_mapper,
            request_options=request_options,
        )


class AsyncLinksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_link(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksLinksRequest | GlobalNetworksLinksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLinkResponse, CreateLinkErrorBody]:
        """Creates a new link for a specified site.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/links"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksLinksRequest | GlobalNetworksLinksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateLinkResponse],
            error_mapper=create_link_error_mapper,
            request_options=request_options,
        )

    async def delete_link(
        self, global_network_id: str, link_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteLinkResponse, DeleteLinkErrorBody]:
        """Deletes an existing link. You must first disassociate the link from any devices and customer gateways.

        Args:
            global_network_id: The ID of the global network.
            link_id: The ID of the link.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/links/{LinkId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("LinkId", link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteLinkResponse],
            error_mapper=delete_link_error_mapper,
            request_options=request_options,
        )

    async def get_links(
        self,
        global_network_id: str,
        *,
        link_ids: list[str] | None = None,
        site_id: str | None = None,
        type_: str | None = None,
        provider: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLinksResponse, GetLinksErrorBody]:
        """Gets information about one or more links in a specified global network. If you specify the site ID, you
        cannot specify the type or provider in the same request. You can specify the type and provider in the same
        request.

        Args:
            global_network_id: The ID of the global network.
            link_ids: One or more link IDs. The maximum is 10.
            site_id: The ID of the site.
            type_: The link type.
            provider: The link provider.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/links"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("linkIds", link_ids),
                param[str | None]("siteId", site_id),
                param[str | None]("type", type_),
                param[str | None]("provider", provider),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLinksResponse],
            error_mapper=get_links_error_mapper,
            request_options=request_options,
        )

    async def update_link(
        self,
        global_network_id: str,
        link_id: str,
        *,
        body: GlobalNetworksLinksRequestUpdateLink | GlobalNetworksLinksRequestUpdateLinkDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateLinkResponse, UpdateLinkErrorBody]:
        """Updates the details for an existing link. To remove information for any of the parameters, specify an empty
        string.

        Args:
            global_network_id: The ID of the global network.
            link_id: The ID of the link.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/links/{LinkId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("LinkId", link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksLinksRequestUpdateLink | GlobalNetworksLinksRequestUpdateLinkDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateLinkResponse],
            error_mapper=update_link_error_mapper,
            request_options=request_options,
        )
