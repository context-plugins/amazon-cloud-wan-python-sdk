from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.connect_peer_associations import AsyncConnectPeerAssociations
from .apis.connect_peers import AsyncConnectPeers
from .apis.connections import AsyncConnections
from .apis.core_networks import AsyncCoreNetworks
from .apis.customer_gateway_associations import AsyncCustomerGatewayAssociations
from .apis.devices import AsyncDevices
from .apis.direct_connect_gateway_attachments import AsyncDirectConnectGatewayAttachments
from .apis.global_networks import AsyncGlobalNetworks
from .apis.link_associations import AsyncLinkAssociations
from .apis.links import AsyncLinks
from .apis.operations import AsyncOperations
from .apis.resource_policy import AsyncResourcePolicy
from .apis.sites import AsyncSites
from .apis.tags import AsyncTags
from .apis.transit_gateway_connect_peer_associations import AsyncTransitGatewayConnectPeerAssociations
from .apis.transit_gateway_registrations import AsyncTransitGatewayRegistrations
from .apis.vpc_attachments import AsyncVpcAttachments
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonCloudWanClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonCloudWanClient(BaseAmazonCloudWanClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonCloudWanClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_CLOUD_WAN_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def connect_peer_associations(self) -> AsyncConnectPeerAssociations:
        return AsyncConnectPeerAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def connect_peers(self) -> AsyncConnectPeers:
        return AsyncConnectPeers(self._raw_client, self._server, self._auth)

    @cached_property
    def connections(self) -> AsyncConnections:
        return AsyncConnections(self._raw_client, self._server, self._auth)

    @cached_property
    def core_networks(self) -> AsyncCoreNetworks:
        return AsyncCoreNetworks(self._raw_client, self._server, self._auth)

    @cached_property
    def customer_gateway_associations(self) -> AsyncCustomerGatewayAssociations:
        return AsyncCustomerGatewayAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def devices(self) -> AsyncDevices:
        return AsyncDevices(self._raw_client, self._server, self._auth)

    @cached_property
    def direct_connect_gateway_attachments(self) -> AsyncDirectConnectGatewayAttachments:
        return AsyncDirectConnectGatewayAttachments(self._raw_client, self._server, self._auth)

    @cached_property
    def global_networks(self) -> AsyncGlobalNetworks:
        return AsyncGlobalNetworks(self._raw_client, self._server, self._auth)

    @cached_property
    def link_associations(self) -> AsyncLinkAssociations:
        return AsyncLinkAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def links(self) -> AsyncLinks:
        return AsyncLinks(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def resource_policy(self) -> AsyncResourcePolicy:
        return AsyncResourcePolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def sites(self) -> AsyncSites:
        return AsyncSites(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_connect_peer_associations(self) -> AsyncTransitGatewayConnectPeerAssociations:
        return AsyncTransitGatewayConnectPeerAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_registrations(self) -> AsyncTransitGatewayRegistrations:
        return AsyncTransitGatewayRegistrations(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_attachments(self) -> AsyncVpcAttachments:
        return AsyncVpcAttachments(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonCloudWanClient
