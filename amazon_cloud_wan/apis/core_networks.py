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
from ..errors.create_core_network_error import CreateCoreNetworkErrorBody, create_core_network_error_mapper
from ..errors.delete_core_network_error import DeleteCoreNetworkErrorBody, delete_core_network_error_mapper
from ..errors.delete_core_network_prefix_list_association_error import (
    DeleteCoreNetworkPrefixListAssociationErrorBody,
    delete_core_network_prefix_list_association_error_mapper,
)
from ..errors.get_core_network_error import GetCoreNetworkErrorBody, get_core_network_error_mapper
from ..errors.list_core_networks_error import ListCoreNetworksErrorBody, list_core_networks_error_mapper
from ..errors.update_core_network_error import UpdateCoreNetworkErrorBody, update_core_network_error_mapper
from ..models.core_networks_request import CoreNetworksRequest, CoreNetworksRequestDict
from ..models.core_networks_request_update_core_network import (
    CoreNetworksRequestUpdateCoreNetwork,
    CoreNetworksRequestUpdateCoreNetworkDict,
)
from ..models.create_core_network_response import CreateCoreNetworkResponse
from ..models.delete_core_network_prefix_list_association_response import DeleteCoreNetworkPrefixListAssociationResponse
from ..models.delete_core_network_response import DeleteCoreNetworkResponse
from ..models.get_core_network_response import GetCoreNetworkResponse
from ..models.list_core_networks_response import ListCoreNetworksResponse
from ..models.update_core_network_response import UpdateCoreNetworkResponse
from ..server.server import Server


class CoreNetworks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CoreNetworksWithRawResponse(client, server, auth)

    def create_core_network(
        self,
        *,
        body: CoreNetworksRequest | CoreNetworksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCoreNetworkResponse:
        """Creates a core network as part of your global network, and optionally, with a core network policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException CoreNetworkPolicyException; ValidationException
                InternalServerException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``CoreNetworkPolicyException | ServiceQuotaExceededException | AccessDeniedException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_core_network(body=body, request_options=request_options))

    def delete_core_network(
        self, core_network_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteCoreNetworkResponse:
        """Deletes a core network along with all core network policies. This can only be done if there are no
        attachments on a core network.

        Args:
            core_network_id: The network ID of the deleted core network.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_core_network(core_network_id, request_options=request_options))

    def delete_core_network_prefix_list_association(
        self, core_network_id: str, prefix_list_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteCoreNetworkPrefixListAssociationResponse:
        """Deletes an association between a core network and a prefix list.

        Args:
            core_network_id: The ID of the core network from which to delete the prefix list association.
            prefix_list_arn: The ARN of the prefix list to disassociate from the core network.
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
            self._with_raw_response.delete_core_network_prefix_list_association(
                core_network_id, prefix_list_arn, request_options=request_options
            ),
        )

    def get_core_network(
        self, core_network_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCoreNetworkResponse:
        """Returns information about the LIVE policy for a core network.

        Args:
            core_network_id: The ID of a core network.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_core_network(core_network_id, request_options=request_options))

    def list_core_networks(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCoreNetworksResponse:
        """Returns a list of owned and shared core networks.

        Args:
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
            self._with_raw_response.list_core_networks(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_core_network(
        self,
        core_network_id: str,
        *,
        body: CoreNetworksRequestUpdateCoreNetwork | CoreNetworksRequestUpdateCoreNetworkDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateCoreNetworkResponse:
        """Updates the description of a core network.

        Args:
            core_network_id: The ID of a core network.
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
            self._with_raw_response.update_core_network(core_network_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CoreNetworksWithRawResponse:
        return self._with_raw_response


class AsyncCoreNetworks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCoreNetworksWithRawResponse(client, server, auth)

    async def create_core_network(
        self,
        *,
        body: CoreNetworksRequest | CoreNetworksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCoreNetworkResponse:
        """Creates a core network as part of your global network, and optionally, with a core network policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException CoreNetworkPolicyException; ValidationException
                InternalServerException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``CoreNetworkPolicyException | ServiceQuotaExceededException | AccessDeniedException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_core_network(body=body, request_options=request_options))

    async def delete_core_network(
        self, core_network_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteCoreNetworkResponse:
        """Deletes a core network along with all core network policies. This can only be done if there are no
        attachments on a core network.

        Args:
            core_network_id: The network ID of the deleted core network.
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
            await self._with_raw_response.delete_core_network(core_network_id, request_options=request_options)
        )

    async def delete_core_network_prefix_list_association(
        self, core_network_id: str, prefix_list_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteCoreNetworkPrefixListAssociationResponse:
        """Deletes an association between a core network and a prefix list.

        Args:
            core_network_id: The ID of the core network from which to delete the prefix list association.
            prefix_list_arn: The ARN of the prefix list to disassociate from the core network.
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
            await self._with_raw_response.delete_core_network_prefix_list_association(
                core_network_id, prefix_list_arn, request_options=request_options
            ),
        )

    async def get_core_network(
        self, core_network_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCoreNetworkResponse:
        """Returns information about the LIVE policy for a core network.

        Args:
            core_network_id: The ID of a core network.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_core_network(core_network_id, request_options=request_options))

    async def list_core_networks(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCoreNetworksResponse:
        """Returns a list of owned and shared core networks.

        Args:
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
            await self._with_raw_response.list_core_networks(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_core_network(
        self,
        core_network_id: str,
        *,
        body: CoreNetworksRequestUpdateCoreNetwork | CoreNetworksRequestUpdateCoreNetworkDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateCoreNetworkResponse:
        """Updates the description of a core network.

        Args:
            core_network_id: The ID of a core network.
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
            await self._with_raw_response.update_core_network(
                core_network_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCoreNetworksWithRawResponse:
        return self._with_raw_response


class CoreNetworksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_core_network(
        self,
        *,
        body: CoreNetworksRequest | CoreNetworksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCoreNetworkResponse, CreateCoreNetworkErrorBody]:
        """Creates a core network as part of your global network, and optionally, with a core network policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/core-networks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CoreNetworksRequest | CoreNetworksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCoreNetworkResponse],
            error_mapper=create_core_network_error_mapper,
            request_options=request_options,
        )

    def delete_core_network(
        self, core_network_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteCoreNetworkResponse, DeleteCoreNetworkErrorBody]:
        """Deletes a core network along with all core network policies. This can only be done if there are no
        attachments on a core network.

        Args:
            core_network_id: The network ID of the deleted core network.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/core-networks/{CoreNetworkId}"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteCoreNetworkResponse],
            error_mapper=delete_core_network_error_mapper,
            request_options=request_options,
        )

    def delete_core_network_prefix_list_association(
        self, core_network_id: str, prefix_list_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteCoreNetworkPrefixListAssociationResponse, DeleteCoreNetworkPrefixListAssociationErrorBody]:
        """Deletes an association between a core network and a prefix list.

        Args:
            core_network_id: The ID of the core network from which to delete the prefix list association.
            prefix_list_arn: The ARN of the prefix list to disassociate from the core network.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/prefix-list/{PrefixListArn}/core-network/{CoreNetworkId}"),
            path_params=[param[str]("CoreNetworkId", core_network_id), param[str]("PrefixListArn", prefix_list_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteCoreNetworkPrefixListAssociationResponse],
            error_mapper=delete_core_network_prefix_list_association_error_mapper,
            request_options=request_options,
        )

    def get_core_network(
        self, core_network_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCoreNetworkResponse, GetCoreNetworkErrorBody]:
        """Returns information about the LIVE policy for a core network.

        Args:
            core_network_id: The ID of a core network.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/core-networks/{CoreNetworkId}"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCoreNetworkResponse],
            error_mapper=get_core_network_error_mapper,
            request_options=request_options,
        )

    def list_core_networks(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoreNetworksResponse, ListCoreNetworksErrorBody]:
        """Returns a list of owned and shared core networks.

        Args:
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/core-networks"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCoreNetworksResponse],
            error_mapper=list_core_networks_error_mapper,
            request_options=request_options,
        )

    def update_core_network(
        self,
        core_network_id: str,
        *,
        body: CoreNetworksRequestUpdateCoreNetwork | CoreNetworksRequestUpdateCoreNetworkDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCoreNetworkResponse, UpdateCoreNetworkErrorBody]:
        """Updates the description of a core network.

        Args:
            core_network_id: The ID of a core network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/core-networks/{CoreNetworkId}"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CoreNetworksRequestUpdateCoreNetwork | CoreNetworksRequestUpdateCoreNetworkDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateCoreNetworkResponse],
            error_mapper=update_core_network_error_mapper,
            request_options=request_options,
        )


class AsyncCoreNetworksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_core_network(
        self,
        *,
        body: CoreNetworksRequest | CoreNetworksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCoreNetworkResponse, CreateCoreNetworkErrorBody]:
        """Creates a core network as part of your global network, and optionally, with a core network policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/core-networks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CoreNetworksRequest | CoreNetworksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCoreNetworkResponse],
            error_mapper=create_core_network_error_mapper,
            request_options=request_options,
        )

    async def delete_core_network(
        self, core_network_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteCoreNetworkResponse, DeleteCoreNetworkErrorBody]:
        """Deletes a core network along with all core network policies. This can only be done if there are no
        attachments on a core network.

        Args:
            core_network_id: The network ID of the deleted core network.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/core-networks/{CoreNetworkId}"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteCoreNetworkResponse],
            error_mapper=delete_core_network_error_mapper,
            request_options=request_options,
        )

    async def delete_core_network_prefix_list_association(
        self, core_network_id: str, prefix_list_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteCoreNetworkPrefixListAssociationResponse, DeleteCoreNetworkPrefixListAssociationErrorBody]:
        """Deletes an association between a core network and a prefix list.

        Args:
            core_network_id: The ID of the core network from which to delete the prefix list association.
            prefix_list_arn: The ARN of the prefix list to disassociate from the core network.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/prefix-list/{PrefixListArn}/core-network/{CoreNetworkId}"),
            path_params=[param[str]("CoreNetworkId", core_network_id), param[str]("PrefixListArn", prefix_list_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteCoreNetworkPrefixListAssociationResponse],
            error_mapper=delete_core_network_prefix_list_association_error_mapper,
            request_options=request_options,
        )

    async def get_core_network(
        self, core_network_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCoreNetworkResponse, GetCoreNetworkErrorBody]:
        """Returns information about the LIVE policy for a core network.

        Args:
            core_network_id: The ID of a core network.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/core-networks/{CoreNetworkId}"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCoreNetworkResponse],
            error_mapper=get_core_network_error_mapper,
            request_options=request_options,
        )

    async def list_core_networks(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoreNetworksResponse, ListCoreNetworksErrorBody]:
        """Returns a list of owned and shared core networks.

        Args:
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/core-networks"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCoreNetworksResponse],
            error_mapper=list_core_networks_error_mapper,
            request_options=request_options,
        )

    async def update_core_network(
        self,
        core_network_id: str,
        *,
        body: CoreNetworksRequestUpdateCoreNetwork | CoreNetworksRequestUpdateCoreNetworkDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCoreNetworkResponse, UpdateCoreNetworkErrorBody]:
        """Updates the description of a core network.

        Args:
            core_network_id: The ID of a core network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/core-networks/{CoreNetworkId}"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CoreNetworksRequestUpdateCoreNetwork | CoreNetworksRequestUpdateCoreNetworkDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateCoreNetworkResponse],
            error_mapper=update_core_network_error_mapper,
            request_options=request_options,
        )
