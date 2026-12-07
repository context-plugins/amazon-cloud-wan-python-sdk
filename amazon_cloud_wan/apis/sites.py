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
from ..errors.create_site_error import CreateSiteErrorBody, create_site_error_mapper
from ..errors.delete_site_error import DeleteSiteErrorBody, delete_site_error_mapper
from ..errors.get_sites_error import GetSitesErrorBody, get_sites_error_mapper
from ..errors.update_site_error import UpdateSiteErrorBody, update_site_error_mapper
from ..models.create_site_response import CreateSiteResponse
from ..models.delete_site_response import DeleteSiteResponse
from ..models.get_sites_response import GetSitesResponse
from ..models.global_networks_sites_request import GlobalNetworksSitesRequest, GlobalNetworksSitesRequestDict
from ..models.global_networks_sites_request_update_site import (
    GlobalNetworksSitesRequestUpdateSite,
    GlobalNetworksSitesRequestUpdateSiteDict,
)
from ..models.update_site_response import UpdateSiteResponse
from ..server.server import Server


class Sites:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SitesWithRawResponse(client, server, auth)

    def create_site(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksSitesRequest | GlobalNetworksSitesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSiteResponse:
        """Creates a new site in a global network.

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
            self._with_raw_response.create_site(global_network_id, body=body, request_options=request_options)
        )

    def delete_site(
        self, global_network_id: str, site_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteSiteResponse:
        """Deletes an existing site. The site cannot be associated with any device or link.

        Args:
            global_network_id: The ID of the global network.
            site_id: The ID of the site.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_site(global_network_id, site_id, request_options=request_options))

    def get_sites(
        self,
        global_network_id: str,
        *,
        site_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetSitesResponse:
        """Gets information about one or more of your sites in a global network.

        Args:
            global_network_id: The ID of the global network.
            site_ids: One or more site IDs. The maximum is 10.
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
            self._with_raw_response.get_sites(
                global_network_id,
                site_ids=site_ids,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_site(
        self,
        global_network_id: str,
        site_id: str,
        *,
        body: GlobalNetworksSitesRequestUpdateSite | GlobalNetworksSitesRequestUpdateSiteDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateSiteResponse:
        """Updates the information for an existing site. To remove information for any of the parameters, specify an
        empty string.

        Args:
            global_network_id: The ID of the global network.
            site_id: The ID of your site.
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
            self._with_raw_response.update_site(global_network_id, site_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SitesWithRawResponse:
        return self._with_raw_response


class AsyncSites:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSitesWithRawResponse(client, server, auth)

    async def create_site(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksSitesRequest | GlobalNetworksSitesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSiteResponse:
        """Creates a new site in a global network.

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
            await self._with_raw_response.create_site(global_network_id, body=body, request_options=request_options)
        )

    async def delete_site(
        self, global_network_id: str, site_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteSiteResponse:
        """Deletes an existing site. The site cannot be associated with any device or link.

        Args:
            global_network_id: The ID of the global network.
            site_id: The ID of the site.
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
            await self._with_raw_response.delete_site(global_network_id, site_id, request_options=request_options)
        )

    async def get_sites(
        self,
        global_network_id: str,
        *,
        site_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSitesResponse:
        """Gets information about one or more of your sites in a global network.

        Args:
            global_network_id: The ID of the global network.
            site_ids: One or more site IDs. The maximum is 10.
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
            await self._with_raw_response.get_sites(
                global_network_id,
                site_ids=site_ids,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_site(
        self,
        global_network_id: str,
        site_id: str,
        *,
        body: GlobalNetworksSitesRequestUpdateSite | GlobalNetworksSitesRequestUpdateSiteDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateSiteResponse:
        """Updates the information for an existing site. To remove information for any of the parameters, specify an
        empty string.

        Args:
            global_network_id: The ID of the global network.
            site_id: The ID of your site.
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
            await self._with_raw_response.update_site(
                global_network_id, site_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSitesWithRawResponse:
        return self._with_raw_response


class SitesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_site(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksSitesRequest | GlobalNetworksSitesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSiteResponse, CreateSiteErrorBody]:
        """Creates a new site in a global network.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/sites"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksSitesRequest | GlobalNetworksSitesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSiteResponse],
            error_mapper=create_site_error_mapper,
            request_options=request_options,
        )

    def delete_site(
        self, global_network_id: str, site_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteSiteResponse, DeleteSiteErrorBody]:
        """Deletes an existing site. The site cannot be associated with any device or link.

        Args:
            global_network_id: The ID of the global network.
            site_id: The ID of the site.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/sites/{SiteId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("SiteId", site_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteSiteResponse],
            error_mapper=delete_site_error_mapper,
            request_options=request_options,
        )

    def get_sites(
        self,
        global_network_id: str,
        *,
        site_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSitesResponse, GetSitesErrorBody]:
        """Gets information about one or more of your sites in a global network.

        Args:
            global_network_id: The ID of the global network.
            site_ids: One or more site IDs. The maximum is 10.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/sites"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("siteIds", site_ids),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSitesResponse],
            error_mapper=get_sites_error_mapper,
            request_options=request_options,
        )

    def update_site(
        self,
        global_network_id: str,
        site_id: str,
        *,
        body: GlobalNetworksSitesRequestUpdateSite | GlobalNetworksSitesRequestUpdateSiteDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSiteResponse, UpdateSiteErrorBody]:
        """Updates the information for an existing site. To remove information for any of the parameters, specify an
        empty string.

        Args:
            global_network_id: The ID of the global network.
            site_id: The ID of your site.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/sites/{SiteId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("SiteId", site_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksSitesRequestUpdateSite | GlobalNetworksSitesRequestUpdateSiteDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateSiteResponse],
            error_mapper=update_site_error_mapper,
            request_options=request_options,
        )


class AsyncSitesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_site(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksSitesRequest | GlobalNetworksSitesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSiteResponse, CreateSiteErrorBody]:
        """Creates a new site in a global network.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/sites"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksSitesRequest | GlobalNetworksSitesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSiteResponse],
            error_mapper=create_site_error_mapper,
            request_options=request_options,
        )

    async def delete_site(
        self, global_network_id: str, site_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteSiteResponse, DeleteSiteErrorBody]:
        """Deletes an existing site. The site cannot be associated with any device or link.

        Args:
            global_network_id: The ID of the global network.
            site_id: The ID of the site.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/sites/{SiteId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("SiteId", site_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteSiteResponse],
            error_mapper=delete_site_error_mapper,
            request_options=request_options,
        )

    async def get_sites(
        self,
        global_network_id: str,
        *,
        site_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSitesResponse, GetSitesErrorBody]:
        """Gets information about one or more of your sites in a global network.

        Args:
            global_network_id: The ID of the global network.
            site_ids: One or more site IDs. The maximum is 10.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/sites"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("siteIds", site_ids),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSitesResponse],
            error_mapper=get_sites_error_mapper,
            request_options=request_options,
        )

    async def update_site(
        self,
        global_network_id: str,
        site_id: str,
        *,
        body: GlobalNetworksSitesRequestUpdateSite | GlobalNetworksSitesRequestUpdateSiteDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSiteResponse, UpdateSiteErrorBody]:
        """Updates the information for an existing site. To remove information for any of the parameters, specify an
        empty string.

        Args:
            global_network_id: The ID of the global network.
            site_id: The ID of your site.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/sites/{SiteId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("SiteId", site_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksSitesRequestUpdateSite | GlobalNetworksSitesRequestUpdateSiteDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateSiteResponse],
            error_mapper=update_site_error_mapper,
            request_options=request_options,
        )
