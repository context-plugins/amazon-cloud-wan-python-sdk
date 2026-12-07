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
from ..errors.create_device_error import CreateDeviceErrorBody, create_device_error_mapper
from ..errors.delete_device_error import DeleteDeviceErrorBody, delete_device_error_mapper
from ..errors.get_devices_error import GetDevicesErrorBody, get_devices_error_mapper
from ..errors.update_device_error import UpdateDeviceErrorBody, update_device_error_mapper
from ..models.create_device_response import CreateDeviceResponse
from ..models.delete_device_response import DeleteDeviceResponse
from ..models.get_devices_response import GetDevicesResponse
from ..models.global_networks_devices_request import GlobalNetworksDevicesRequest, GlobalNetworksDevicesRequestDict
from ..models.global_networks_devices_request_update_device import (
    GlobalNetworksDevicesRequestUpdateDevice,
    GlobalNetworksDevicesRequestUpdateDeviceDict,
)
from ..models.update_device_response import UpdateDeviceResponse
from ..server.server import Server


class Devices:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DevicesWithRawResponse(client, server, auth)

    def create_device(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksDevicesRequest | GlobalNetworksDevicesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDeviceResponse:
        """Creates a new device in a global network. If you specify both a site ID and a location, the location of the
        site is used for visualization in the Network Manager console.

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
            self._with_raw_response.create_device(global_network_id, body=body, request_options=request_options)
        )

    def delete_device(
        self, global_network_id: str, device_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteDeviceResponse:
        """Deletes an existing device. You must first disassociate the device from any links and customer gateways.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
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
            self._with_raw_response.delete_device(global_network_id, device_id, request_options=request_options)
        )

    def get_devices(
        self,
        global_network_id: str,
        *,
        device_ids: list[str] | None = None,
        site_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetDevicesResponse:
        """Gets information about one or more of your devices in a global network.

        Args:
            global_network_id: The ID of the global network.
            device_ids: One or more device IDs. The maximum is 10.
            site_id: The ID of the site.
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
            self._with_raw_response.get_devices(
                global_network_id,
                device_ids=device_ids,
                site_id=site_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_device(
        self,
        global_network_id: str,
        device_id: str,
        *,
        body: GlobalNetworksDevicesRequestUpdateDevice | GlobalNetworksDevicesRequestUpdateDeviceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDeviceResponse:
        """Updates the details for an existing device. To remove information for any of the parameters, specify an empty
        string.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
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
            self._with_raw_response.update_device(
                global_network_id, device_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DevicesWithRawResponse:
        return self._with_raw_response


class AsyncDevices:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDevicesWithRawResponse(client, server, auth)

    async def create_device(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksDevicesRequest | GlobalNetworksDevicesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDeviceResponse:
        """Creates a new device in a global network. If you specify both a site ID and a location, the location of the
        site is used for visualization in the Network Manager console.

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
            await self._with_raw_response.create_device(global_network_id, body=body, request_options=request_options)
        )

    async def delete_device(
        self, global_network_id: str, device_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteDeviceResponse:
        """Deletes an existing device. You must first disassociate the device from any links and customer gateways.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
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
            await self._with_raw_response.delete_device(global_network_id, device_id, request_options=request_options)
        )

    async def get_devices(
        self,
        global_network_id: str,
        *,
        device_ids: list[str] | None = None,
        site_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetDevicesResponse:
        """Gets information about one or more of your devices in a global network.

        Args:
            global_network_id: The ID of the global network.
            device_ids: One or more device IDs. The maximum is 10.
            site_id: The ID of the site.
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
            await self._with_raw_response.get_devices(
                global_network_id,
                device_ids=device_ids,
                site_id=site_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_device(
        self,
        global_network_id: str,
        device_id: str,
        *,
        body: GlobalNetworksDevicesRequestUpdateDevice | GlobalNetworksDevicesRequestUpdateDeviceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDeviceResponse:
        """Updates the details for an existing device. To remove information for any of the parameters, specify an empty
        string.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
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
            await self._with_raw_response.update_device(
                global_network_id, device_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDevicesWithRawResponse:
        return self._with_raw_response


class DevicesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_device(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksDevicesRequest | GlobalNetworksDevicesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeviceResponse, CreateDeviceErrorBody]:
        """Creates a new device in a global network. If you specify both a site ID and a location, the location of the
        site is used for visualization in the Network Manager console.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/devices"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksDevicesRequest | GlobalNetworksDevicesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDeviceResponse],
            error_mapper=create_device_error_mapper,
            request_options=request_options,
        )

    def delete_device(
        self, global_network_id: str, device_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDeviceResponse, DeleteDeviceErrorBody]:
        """Deletes an existing device. You must first disassociate the device from any links and customer gateways.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/devices/{DeviceId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("DeviceId", device_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDeviceResponse],
            error_mapper=delete_device_error_mapper,
            request_options=request_options,
        )

    def get_devices(
        self,
        global_network_id: str,
        *,
        device_ids: list[str] | None = None,
        site_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDevicesResponse, GetDevicesErrorBody]:
        """Gets information about one or more of your devices in a global network.

        Args:
            global_network_id: The ID of the global network.
            device_ids: One or more device IDs. The maximum is 10.
            site_id: The ID of the site.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/devices"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("deviceIds", device_ids),
                param[str | None]("siteId", site_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDevicesResponse],
            error_mapper=get_devices_error_mapper,
            request_options=request_options,
        )

    def update_device(
        self,
        global_network_id: str,
        device_id: str,
        *,
        body: GlobalNetworksDevicesRequestUpdateDevice | GlobalNetworksDevicesRequestUpdateDeviceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDeviceResponse, UpdateDeviceErrorBody]:
        """Updates the details for an existing device. To remove information for any of the parameters, specify an empty
        string.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/devices/{DeviceId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("DeviceId", device_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GlobalNetworksDevicesRequestUpdateDevice | GlobalNetworksDevicesRequestUpdateDeviceDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDeviceResponse],
            error_mapper=update_device_error_mapper,
            request_options=request_options,
        )


class AsyncDevicesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_device(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksDevicesRequest | GlobalNetworksDevicesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeviceResponse, CreateDeviceErrorBody]:
        """Creates a new device in a global network. If you specify both a site ID and a location, the location of the
        site is used for visualization in the Network Manager console.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/devices"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksDevicesRequest | GlobalNetworksDevicesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDeviceResponse],
            error_mapper=create_device_error_mapper,
            request_options=request_options,
        )

    async def delete_device(
        self, global_network_id: str, device_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDeviceResponse, DeleteDeviceErrorBody]:
        """Deletes an existing device. You must first disassociate the device from any links and customer gateways.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/devices/{DeviceId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("DeviceId", device_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDeviceResponse],
            error_mapper=delete_device_error_mapper,
            request_options=request_options,
        )

    async def get_devices(
        self,
        global_network_id: str,
        *,
        device_ids: list[str] | None = None,
        site_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDevicesResponse, GetDevicesErrorBody]:
        """Gets information about one or more of your devices in a global network.

        Args:
            global_network_id: The ID of the global network.
            device_ids: One or more device IDs. The maximum is 10.
            site_id: The ID of the site.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/devices"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[list[str] | None]("deviceIds", device_ids),
                param[str | None]("siteId", site_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDevicesResponse],
            error_mapper=get_devices_error_mapper,
            request_options=request_options,
        )

    async def update_device(
        self,
        global_network_id: str,
        device_id: str,
        *,
        body: GlobalNetworksDevicesRequestUpdateDevice | GlobalNetworksDevicesRequestUpdateDeviceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDeviceResponse, UpdateDeviceErrorBody]:
        """Updates the details for an existing device. To remove information for any of the parameters, specify an empty
        string.

        Args:
            global_network_id: The ID of the global network.
            device_id: The ID of the device.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/devices/{DeviceId}"),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("DeviceId", device_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GlobalNetworksDevicesRequestUpdateDevice | GlobalNetworksDevicesRequestUpdateDeviceDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDeviceResponse],
            error_mapper=update_device_error_mapper,
            request_options=request_options,
        )
