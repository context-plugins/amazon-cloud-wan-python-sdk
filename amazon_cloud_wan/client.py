from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.connect_peer_associations import ConnectPeerAssociations
from .apis.connect_peers import ConnectPeers
from .apis.connections import Connections
from .apis.core_networks import CoreNetworks
from .apis.customer_gateway_associations import CustomerGatewayAssociations
from .apis.devices import Devices
from .apis.direct_connect_gateway_attachments import DirectConnectGatewayAttachments
from .apis.global_networks import GlobalNetworks
from .apis.link_associations import LinkAssociations
from .apis.links import Links
from .apis.operations import Operations
from .apis.resource_policy import ResourcePolicy
from .apis.sites import Sites
from .apis.tags import Tags
from .apis.transit_gateway_connect_peer_associations import TransitGatewayConnectPeerAssociations
from .apis.transit_gateway_registrations import TransitGatewayRegistrations
from .apis.vpc_attachments import VpcAttachments
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonCloudWanClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonCloudWanClient(BaseAmazonCloudWanClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def connect_peer_associations(self) -> ConnectPeerAssociations:
        return ConnectPeerAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def connect_peers(self) -> ConnectPeers:
        return ConnectPeers(self._raw_client, self._server, self._auth)

    @cached_property
    def connections(self) -> Connections:
        return Connections(self._raw_client, self._server, self._auth)

    @cached_property
    def core_networks(self) -> CoreNetworks:
        return CoreNetworks(self._raw_client, self._server, self._auth)

    @cached_property
    def customer_gateway_associations(self) -> CustomerGatewayAssociations:
        return CustomerGatewayAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def devices(self) -> Devices:
        return Devices(self._raw_client, self._server, self._auth)

    @cached_property
    def direct_connect_gateway_attachments(self) -> DirectConnectGatewayAttachments:
        return DirectConnectGatewayAttachments(self._raw_client, self._server, self._auth)

    @cached_property
    def global_networks(self) -> GlobalNetworks:
        return GlobalNetworks(self._raw_client, self._server, self._auth)

    @cached_property
    def link_associations(self) -> LinkAssociations:
        return LinkAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def links(self) -> Links:
        return Links(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def resource_policy(self) -> ResourcePolicy:
        return ResourcePolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def sites(self) -> Sites:
        return Sites(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_connect_peer_associations(self) -> TransitGatewayConnectPeerAssociations:
        return TransitGatewayConnectPeerAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_registrations(self) -> TransitGatewayRegistrations:
        return TransitGatewayRegistrations(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_attachments(self) -> VpcAttachments:
        return VpcAttachments(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonCloudWanClient
