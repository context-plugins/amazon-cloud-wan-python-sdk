from __future__ import annotations

from typing import Any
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
from ..errors.delete_resource_policy_error import DeleteResourcePolicyErrorBody, delete_resource_policy_error_mapper
from ..errors.get_resource_policy_error import GetResourcePolicyErrorBody, get_resource_policy_error_mapper
from ..errors.put_resource_policy_error import PutResourcePolicyErrorBody, put_resource_policy_error_mapper
from ..models.get_resource_policy_response import GetResourcePolicyResponse
from ..models.resource_policy_request import ResourcePolicyRequest, ResourcePolicyRequestDict
from ..server.server import Server


class ResourcePolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ResourcePolicyWithRawResponse(client, server, auth)

    def delete_resource_policy(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a resource policy for the specified resource. This revokes the access of the principals specified in
        the resource policy.

        Args:
            resource_arn: The ARN of the policy to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_resource_policy(resource_arn, request_options=request_options))

    def get_resource_policy(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetResourcePolicyResponse:
        """Returns information about a resource policy.

        Args:
            resource_arn: The ARN of the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.get_resource_policy(resource_arn, request_options=request_options))

    def put_resource_policy(
        self,
        resource_arn: str,
        *,
        body: ResourcePolicyRequest | ResourcePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates or updates a resource policy.

        Args:
            resource_arn: The ARN of the resource policy.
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
            self._with_raw_response.put_resource_policy(resource_arn, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ResourcePolicyWithRawResponse:
        return self._with_raw_response


class AsyncResourcePolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncResourcePolicyWithRawResponse(client, server, auth)

    async def delete_resource_policy(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a resource policy for the specified resource. This revokes the access of the principals specified in
        the resource policy.

        Args:
            resource_arn: The ARN of the policy to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_resource_policy(resource_arn, request_options=request_options)
        )

    async def get_resource_policy(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetResourcePolicyResponse:
        """Returns information about a resource policy.

        Args:
            resource_arn: The ARN of the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_resource_policy(resource_arn, request_options=request_options))

    async def put_resource_policy(
        self,
        resource_arn: str,
        *,
        body: ResourcePolicyRequest | ResourcePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates or updates a resource policy.

        Args:
            resource_arn: The ARN of the resource policy.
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
            await self._with_raw_response.put_resource_policy(resource_arn, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncResourcePolicyWithRawResponse:
        return self._with_raw_response


class ResourcePolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_resource_policy(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteResourcePolicyErrorBody]:
        """Deletes a resource policy for the specified resource. This revokes the access of the principals specified in
        the resource policy.

        Args:
            resource_arn: The ARN of the policy to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/resource-policy/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    def get_resource_policy(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetResourcePolicyResponse, GetResourcePolicyErrorBody]:
        """Returns information about a resource policy.

        Args:
            resource_arn: The ARN of the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/resource-policy/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResourcePolicyResponse],
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    def put_resource_policy(
        self,
        resource_arn: str,
        *,
        body: ResourcePolicyRequest | ResourcePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutResourcePolicyErrorBody]:
        """Creates or updates a resource policy.

        Args:
            resource_arn: The ARN of the resource policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/resource-policy/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourcePolicyRequest | ResourcePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )


class AsyncResourcePolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_resource_policy(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteResourcePolicyErrorBody]:
        """Deletes a resource policy for the specified resource. This revokes the access of the principals specified in
        the resource policy.

        Args:
            resource_arn: The ARN of the policy to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/resource-policy/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def get_resource_policy(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetResourcePolicyResponse, GetResourcePolicyErrorBody]:
        """Returns information about a resource policy.

        Args:
            resource_arn: The ARN of the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/resource-policy/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResourcePolicyResponse],
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def put_resource_policy(
        self,
        resource_arn: str,
        *,
        body: ResourcePolicyRequest | ResourcePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutResourcePolicyErrorBody]:
        """Creates or updates a resource policy.

        Args:
            resource_arn: The ARN of the resource policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/resource-policy/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourcePolicyRequest | ResourcePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )
