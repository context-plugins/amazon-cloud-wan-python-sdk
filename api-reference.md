# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonCloudWanClient](amazon_cloud_wan/client.py)

## ConnectPeerAssociations

> Source: [ConnectPeerAssociations](amazon_cloud_wan/apis/connect_peer_associations.py)

<details>
<summary><code>def associate_connect_peer(global_network_id: str, *, body: GlobalNetworksConnectPeerAssociationsRequest | GlobalNetworksConnectPeerAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AssociateConnectPeerResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a core network Connect peer with a device and optionally, with a link. If you specify a link, it must be associated with the specified device. You can only associate core network Connect peers that have been created on a core network Connect attachment on a core network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connect_peer_associations.associate_connect_peer("some example string")
    # TODO: Handle 'response' of type AssociateConnectPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateConnectPeerErrorBody
```

**Async**

```python
try:
    response = await async_client.connect_peer_associations.associate_connect_peer("some example string")
    # TODO: Handle 'response' of type AssociateConnectPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateConnectPeerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of your global network. |
| <code>body</code> | <code>[GlobalNetworksConnectPeerAssociationsRequest](amazon_cloud_wan/models/global_networks_connect_peer_associations_request.py) \| [GlobalNetworksConnectPeerAssociationsRequestDict](amazon_cloud_wan/models/global_networks_connect_peer_associations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AssociateConnectPeerResponse](amazon_cloud_wan/models/associate_connect_peer_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[AssociateConnectPeerErrorBody](amazon_cloud_wan/errors/associate_connect_peer_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_connect_peer(global_network_id: str, connect_peer_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DisassociateConnectPeerResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a core network Connect peer from a device and a link.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connect_peer_associations.disassociate_connect_peer("some example string", "some example string")
    # TODO: Handle 'response' of type DisassociateConnectPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateConnectPeerErrorBody
```

**Async**

```python
try:
    response = await async_client.connect_peer_associations.disassociate_connect_peer(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DisassociateConnectPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateConnectPeerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>connect_peer_id</code> | <code>str</code> | The ID of the Connect peer to disassociate from a device. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DisassociateConnectPeerResponse](amazon_cloud_wan/models/disassociate_connect_peer_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DisassociateConnectPeerErrorBody](amazon_cloud_wan/errors/disassociate_connect_peer_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_connect_peer_associations(global_network_id: str, *, connect_peer_ids: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetConnectPeerAssociationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a core network Connect peer associations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connect_peer_associations.get_connect_peer_associations("some example string")
    # TODO: Handle 'response' of type GetConnectPeerAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConnectPeerAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.connect_peer_associations.get_connect_peer_associations("some example string")
    # TODO: Handle 'response' of type GetConnectPeerAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConnectPeerAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>connect_peer_ids</code> | <code>list&#91;str&#93; \| None</code> | The IDs of the Connect peers.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetConnectPeerAssociationsResponse](amazon_cloud_wan/models/get_connect_peer_associations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetConnectPeerAssociationsErrorBody](amazon_cloud_wan/errors/get_connect_peer_associations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ConnectPeers

> Source: [ConnectPeers](amazon_cloud_wan/apis/connect_peers.py)

<details>
<summary><code>def create_connect_peer(*, body: ConnectPeersRequest | ConnectPeersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateConnectPeerResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a core network Connect peer for a specified core network connect attachment between a core network and an appliance. The peer address and transit gateway address must be the same IP address family (IPv4 or IPv6).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connect_peers.create_connect_peer()
    # TODO: Handle 'response' of type CreateConnectPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConnectPeerErrorBody
```

**Async**

```python
try:
    response = await async_client.connect_peers.create_connect_peer()
    # TODO: Handle 'response' of type CreateConnectPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConnectPeerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ConnectPeersRequest](amazon_cloud_wan/models/connect_peers_request.py) \| [ConnectPeersRequestDict](amazon_cloud_wan/models/connect_peers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateConnectPeerResponse](amazon_cloud_wan/models/create_connect_peer_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[CreateConnectPeerErrorBody](amazon_cloud_wan/errors/create_connect_peer_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_connect_peer(connect_peer_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteConnectPeerResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Connect peer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connect_peers.delete_connect_peer("some example string")
    # TODO: Handle 'response' of type DeleteConnectPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConnectPeerErrorBody
```

**Async**

```python
try:
    response = await async_client.connect_peers.delete_connect_peer("some example string")
    # TODO: Handle 'response' of type DeleteConnectPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConnectPeerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>connect_peer_id</code> | <code>str</code> | The ID of the deleted Connect peer. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteConnectPeerResponse](amazon_cloud_wan/models/delete_connect_peer_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DeleteConnectPeerErrorBody](amazon_cloud_wan/errors/delete_connect_peer_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_connect_peer(connect_peer_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetConnectPeerResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a core network Connect peer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connect_peers.get_connect_peer("some example string")
    # TODO: Handle 'response' of type GetConnectPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConnectPeerErrorBody
```

**Async**

```python
try:
    response = await async_client.connect_peers.get_connect_peer("some example string")
    # TODO: Handle 'response' of type GetConnectPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConnectPeerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>connect_peer_id</code> | <code>str</code> | The ID of the Connect peer. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetConnectPeerResponse](amazon_cloud_wan/models/get_connect_peer_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetConnectPeerErrorBody](amazon_cloud_wan/errors/get_connect_peer_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_connect_peers(*, core_network_id: str | None = None, connect_attachment_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListConnectPeersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of core network Connect peers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connect_peers.list_connect_peers()
    # TODO: Handle 'response' of type ListConnectPeersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConnectPeersErrorBody
```

**Async**

```python
try:
    response = await async_client.connect_peers.list_connect_peers()
    # TODO: Handle 'response' of type ListConnectPeersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConnectPeersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str \| None</code> | The ID of a core network.<br>**Default**: <code>None</code> |
| <code>connect_attachment_id</code> | <code>str \| None</code> | The ID of the attachment.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListConnectPeersResponse](amazon_cloud_wan/models/list_connect_peers_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[ListConnectPeersErrorBody](amazon_cloud_wan/errors/list_connect_peers_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Connections

> Source: [Connections](amazon_cloud_wan/apis/connections.py)

<details>
<summary><code>def create_connection(global_network_id: str, *, body: GlobalNetworksConnectionsRequest | GlobalNetworksConnectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateConnectionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a connection between two devices. The devices can be a physical or virtual appliance that connects to a third-party appliance in a VPC, or a physical appliance that connects to another physical appliance in an on-premises network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connections.create_connection("some example string")
    # TODO: Handle 'response' of type CreateConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.connections.create_connection("some example string")
    # TODO: Handle 'response' of type CreateConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>body</code> | <code>[GlobalNetworksConnectionsRequest](amazon_cloud_wan/models/global_networks_connections_request.py) \| [GlobalNetworksConnectionsRequestDict](amazon_cloud_wan/models/global_networks_connections_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateConnectionResponse](amazon_cloud_wan/models/create_connection_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[CreateConnectionErrorBody](amazon_cloud_wan/errors/create_connection_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_connection(global_network_id: str, connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteConnectionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified connection in your global network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connections.delete_connection("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.connections.delete_connection("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>connection_id</code> | <code>str</code> | The ID of the connection. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteConnectionResponse](amazon_cloud_wan/models/delete_connection_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DeleteConnectionErrorBody](amazon_cloud_wan/errors/delete_connection_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_connections(global_network_id: str, *, connection_ids: list[str] | None = None, device_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetConnectionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about one or more of your connections in a global network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connections.get_connections("some example string")
    # TODO: Handle 'response' of type GetConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConnectionsErrorBody
```

**Async**

```python
try:
    response = await async_client.connections.get_connections("some example string")
    # TODO: Handle 'response' of type GetConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConnectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>connection_ids</code> | <code>list&#91;str&#93; \| None</code> | One or more connection IDs.<br>**Default**: <code>None</code> |
| <code>device_id</code> | <code>str \| None</code> | The ID of the device.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetConnectionsResponse](amazon_cloud_wan/models/get_connections_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetConnectionsErrorBody](amazon_cloud_wan/errors/get_connections_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_connection(global_network_id: str, connection_id: str, *, body: GlobalNetworksConnectionsRequestUpdateConnection | GlobalNetworksConnectionsRequestUpdateConnectionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateConnectionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the information for an existing connection. To remove information for any of the parameters, specify an empty string.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.connections.update_connection("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.connections.update_connection("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>connection_id</code> | <code>str</code> | The ID of the connection. |
| <code>body</code> | <code>[GlobalNetworksConnectionsRequestUpdateConnection](amazon_cloud_wan/models/global_networks_connections_request_update_connection.py) \| [GlobalNetworksConnectionsRequestUpdateConnectionDict](amazon_cloud_wan/models/global_networks_connections_request_update_connection.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateConnectionResponse](amazon_cloud_wan/models/update_connection_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[UpdateConnectionErrorBody](amazon_cloud_wan/errors/update_connection_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CoreNetworks

> Source: [CoreNetworks](amazon_cloud_wan/apis/core_networks.py)

<details>
<summary><code>def create_core_network(*, body: CoreNetworksRequest | CoreNetworksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateCoreNetworkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a core network as part of your global network, and optionally, with a core network policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.core_networks.create_core_network()
    # TODO: Handle 'response' of type CreateCoreNetworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCoreNetworkErrorBody
```

**Async**

```python
try:
    response = await async_client.core_networks.create_core_network()
    # TODO: Handle 'response' of type CreateCoreNetworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCoreNetworkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CoreNetworksRequest](amazon_cloud_wan/models/core_networks_request.py) \| [CoreNetworksRequestDict](amazon_cloud_wan/models/core_networks_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateCoreNetworkResponse](amazon_cloud_wan/models/create_core_network_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[CreateCoreNetworkErrorBody](amazon_cloud_wan/errors/create_core_network_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CoreNetworkPolicyException](amazon_cloud_wan/models/core_network_policy_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_core_network(core_network_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteCoreNetworkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a core network along with all core network policies. This can only be done if there are no attachments on a core network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.core_networks.delete_core_network("some example string")
    # TODO: Handle 'response' of type DeleteCoreNetworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCoreNetworkErrorBody
```

**Async**

```python
try:
    response = await async_client.core_networks.delete_core_network("some example string")
    # TODO: Handle 'response' of type DeleteCoreNetworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCoreNetworkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The network ID of the deleted core network. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteCoreNetworkResponse](amazon_cloud_wan/models/delete_core_network_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DeleteCoreNetworkErrorBody](amazon_cloud_wan/errors/delete_core_network_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_core_network_prefix_list_association(core_network_id: str, prefix_list_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteCoreNetworkPrefixListAssociationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an association between a core network and a prefix list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.core_networks.delete_core_network_prefix_list_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DeleteCoreNetworkPrefixListAssociationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCoreNetworkPrefixListAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.core_networks.delete_core_network_prefix_list_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DeleteCoreNetworkPrefixListAssociationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCoreNetworkPrefixListAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The ID of the core network from which to delete the prefix list association. |
| <code>prefix_list_arn</code> | <code>str</code> | The ARN of the prefix list to disassociate from the core network. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteCoreNetworkPrefixListAssociationResponse](amazon_cloud_wan/models/delete_core_network_prefix_list_association_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DeleteCoreNetworkPrefixListAssociationErrorBody](amazon_cloud_wan/errors/delete_core_network_prefix_list_association_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_core_network(core_network_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetCoreNetworkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the LIVE policy for a core network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.core_networks.get_core_network("some example string")
    # TODO: Handle 'response' of type GetCoreNetworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCoreNetworkErrorBody
```

**Async**

```python
try:
    response = await async_client.core_networks.get_core_network("some example string")
    # TODO: Handle 'response' of type GetCoreNetworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCoreNetworkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The ID of a core network. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetCoreNetworkResponse](amazon_cloud_wan/models/get_core_network_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetCoreNetworkErrorBody](amazon_cloud_wan/errors/get_core_network_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_core_networks(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCoreNetworksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of owned and shared core networks.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.core_networks.list_core_networks()
    # TODO: Handle 'response' of type ListCoreNetworksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCoreNetworksErrorBody
```

**Async**

```python
try:
    response = await async_client.core_networks.list_core_networks()
    # TODO: Handle 'response' of type ListCoreNetworksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCoreNetworksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListCoreNetworksResponse](amazon_cloud_wan/models/list_core_networks_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[ListCoreNetworksErrorBody](amazon_cloud_wan/errors/list_core_networks_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_core_network(core_network_id: str, *, body: CoreNetworksRequestUpdateCoreNetwork | CoreNetworksRequestUpdateCoreNetworkDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateCoreNetworkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the description of a core network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.core_networks.update_core_network("some example string")
    # TODO: Handle 'response' of type UpdateCoreNetworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCoreNetworkErrorBody
```

**Async**

```python
try:
    response = await async_client.core_networks.update_core_network("some example string")
    # TODO: Handle 'response' of type UpdateCoreNetworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCoreNetworkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The ID of a core network. |
| <code>body</code> | <code>[CoreNetworksRequestUpdateCoreNetwork](amazon_cloud_wan/models/core_networks_request_update_core_network.py) \| [CoreNetworksRequestUpdateCoreNetworkDict](amazon_cloud_wan/models/core_networks_request_update_core_network.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateCoreNetworkResponse](amazon_cloud_wan/models/update_core_network_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[UpdateCoreNetworkErrorBody](amazon_cloud_wan/errors/update_core_network_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CustomerGatewayAssociations

> Source: [CustomerGatewayAssociations](amazon_cloud_wan/apis/customer_gateway_associations.py)

<details>
<summary><code>def associate_customer_gateway(global_network_id: str, *, body: GlobalNetworksCustomerGatewayAssociationsRequest | GlobalNetworksCustomerGatewayAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AssociateCustomerGatewayResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a customer gateway with a device and optionally, with a link. If you specify a link, it must be associated with the specified device. You can only associate customer gateways that are connected to a VPN attachment on a transit gateway or core network registered in your global network. When you register a transit gateway or core network, customer gateways that are connected to the transit gateway are automatically included in the global network. To list customer gateways that are connected to a transit gateway, use the DescribeVpnConnections EC2 API and filter by transit-gateway-id. You cannot associate a customer gateway with more than one device and link.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.customer_gateway_associations.associate_customer_gateway("some example string")
    # TODO: Handle 'response' of type AssociateCustomerGatewayResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateCustomerGatewayErrorBody
```

**Async**

```python
try:
    response = await async_client.customer_gateway_associations.associate_customer_gateway("some example string")
    # TODO: Handle 'response' of type AssociateCustomerGatewayResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateCustomerGatewayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>body</code> | <code>[GlobalNetworksCustomerGatewayAssociationsRequest](amazon_cloud_wan/models/global_networks_customer_gateway_associations_request.py) \| [GlobalNetworksCustomerGatewayAssociationsRequestDict](amazon_cloud_wan/models/global_networks_customer_gateway_associations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AssociateCustomerGatewayResponse](amazon_cloud_wan/models/associate_customer_gateway_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[AssociateCustomerGatewayErrorBody](amazon_cloud_wan/errors/associate_customer_gateway_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_customer_gateway(global_network_id: str, customer_gateway_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> DisassociateCustomerGatewayResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a customer gateway from a device and a link.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.customer_gateway_associations.disassociate_customer_gateway(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DisassociateCustomerGatewayResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateCustomerGatewayErrorBody
```

**Async**

```python
try:
    response = await async_client.customer_gateway_associations.disassociate_customer_gateway(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DisassociateCustomerGatewayResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateCustomerGatewayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>customer_gateway_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the customer gateway. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DisassociateCustomerGatewayResponse](amazon_cloud_wan/models/disassociate_customer_gateway_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DisassociateCustomerGatewayErrorBody](amazon_cloud_wan/errors/disassociate_customer_gateway_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_customer_gateway_associations(global_network_id: str, *, customer_gateway_arns: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetCustomerGatewayAssociationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the association information for customer gateways that are associated with devices and links in your global network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.customer_gateway_associations.get_customer_gateway_associations("some example string")
    # TODO: Handle 'response' of type GetCustomerGatewayAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCustomerGatewayAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.customer_gateway_associations.get_customer_gateway_associations("some example string")
    # TODO: Handle 'response' of type GetCustomerGatewayAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCustomerGatewayAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>customer_gateway_arns</code> | <code>list&#91;str&#93; \| None</code> | One or more customer gateway Amazon Resource Names (ARNs). The maximum is 10.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetCustomerGatewayAssociationsResponse](amazon_cloud_wan/models/get_customer_gateway_associations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetCustomerGatewayAssociationsErrorBody](amazon_cloud_wan/errors/get_customer_gateway_associations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Devices

> Source: [Devices](amazon_cloud_wan/apis/devices.py)

<details>
<summary><code>def create_device(global_network_id: str, *, body: GlobalNetworksDevicesRequest | GlobalNetworksDevicesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateDeviceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new device in a global network. If you specify both a site ID and a location, the location of the site is used for visualization in the Network Manager console.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.devices.create_device("some example string")
    # TODO: Handle 'response' of type CreateDeviceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDeviceErrorBody
```

**Async**

```python
try:
    response = await async_client.devices.create_device("some example string")
    # TODO: Handle 'response' of type CreateDeviceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>body</code> | <code>[GlobalNetworksDevicesRequest](amazon_cloud_wan/models/global_networks_devices_request.py) \| [GlobalNetworksDevicesRequestDict](amazon_cloud_wan/models/global_networks_devices_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateDeviceResponse](amazon_cloud_wan/models/create_device_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[CreateDeviceErrorBody](amazon_cloud_wan/errors/create_device_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_device(global_network_id: str, device_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteDeviceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing device. You must first disassociate the device from any links and customer gateways.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.devices.delete_device("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteDeviceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDeviceErrorBody
```

**Async**

```python
try:
    response = await async_client.devices.delete_device("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteDeviceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>device_id</code> | <code>str</code> | The ID of the device. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteDeviceResponse](amazon_cloud_wan/models/delete_device_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DeleteDeviceErrorBody](amazon_cloud_wan/errors/delete_device_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_devices(global_network_id: str, *, device_ids: list[str] | None = None, site_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetDevicesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about one or more of your devices in a global network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.devices.get_devices("some example string")
    # TODO: Handle 'response' of type GetDevicesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDevicesErrorBody
```

**Async**

```python
try:
    response = await async_client.devices.get_devices("some example string")
    # TODO: Handle 'response' of type GetDevicesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDevicesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>device_ids</code> | <code>list&#91;str&#93; \| None</code> | One or more device IDs. The maximum is 10.<br>**Default**: <code>None</code> |
| <code>site_id</code> | <code>str \| None</code> | The ID of the site.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetDevicesResponse](amazon_cloud_wan/models/get_devices_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetDevicesErrorBody](amazon_cloud_wan/errors/get_devices_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_device(global_network_id: str, device_id: str, *, body: GlobalNetworksDevicesRequestUpdateDevice | GlobalNetworksDevicesRequestUpdateDeviceDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateDeviceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the details for an existing device. To remove information for any of the parameters, specify an empty string.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.devices.update_device("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateDeviceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDeviceErrorBody
```

**Async**

```python
try:
    response = await async_client.devices.update_device("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateDeviceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>device_id</code> | <code>str</code> | The ID of the device. |
| <code>body</code> | <code>[GlobalNetworksDevicesRequestUpdateDevice](amazon_cloud_wan/models/global_networks_devices_request_update_device.py) \| [GlobalNetworksDevicesRequestUpdateDeviceDict](amazon_cloud_wan/models/global_networks_devices_request_update_device.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateDeviceResponse](amazon_cloud_wan/models/update_device_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[UpdateDeviceErrorBody](amazon_cloud_wan/errors/update_device_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DirectConnectGatewayAttachments

> Source: [DirectConnectGatewayAttachments](amazon_cloud_wan/apis/direct_connect_gateway_attachments.py)

<details>
<summary><code>def create_direct_connect_gateway_attachment(*, body: DirectConnectGatewayAttachmentsRequest | DirectConnectGatewayAttachmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateDirectConnectGatewayAttachmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon Web Services Direct Connect gateway attachment

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.direct_connect_gateway_attachments.create_direct_connect_gateway_attachment()
    # TODO: Handle 'response' of type CreateDirectConnectGatewayAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDirectConnectGatewayAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.direct_connect_gateway_attachments.create_direct_connect_gateway_attachment()
    # TODO: Handle 'response' of type CreateDirectConnectGatewayAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDirectConnectGatewayAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DirectConnectGatewayAttachmentsRequest](amazon_cloud_wan/models/direct_connect_gateway_attachments_request.py) \| [DirectConnectGatewayAttachmentsRequestDict](amazon_cloud_wan/models/direct_connect_gateway_attachments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateDirectConnectGatewayAttachmentResponse](amazon_cloud_wan/models/create_direct_connect_gateway_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[CreateDirectConnectGatewayAttachmentErrorBody](amazon_cloud_wan/errors/create_direct_connect_gateway_attachment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_direct_connect_gateway_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetDirectConnectGatewayAttachmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific Amazon Web Services Direct Connect gateway attachment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.direct_connect_gateway_attachments.get_direct_connect_gateway_attachment("some example string")
    # TODO: Handle 'response' of type GetDirectConnectGatewayAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDirectConnectGatewayAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.direct_connect_gateway_attachments.get_direct_connect_gateway_attachment(
        "some example string"
    )
    # TODO: Handle 'response' of type GetDirectConnectGatewayAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDirectConnectGatewayAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attachment_id</code> | <code>str</code> | The ID of the Direct Connect gateway attachment that you want to see details about. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetDirectConnectGatewayAttachmentResponse](amazon_cloud_wan/models/get_direct_connect_gateway_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetDirectConnectGatewayAttachmentErrorBody](amazon_cloud_wan/errors/get_direct_connect_gateway_attachment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_direct_connect_gateway_attachment(attachment_id: str, *, body: DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachment | DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachmentDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateDirectConnectGatewayAttachmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the edge locations associated with an Amazon Web Services Direct Connect gateway attachment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.direct_connect_gateway_attachments.update_direct_connect_gateway_attachment("some example string")
    # TODO: Handle 'response' of type UpdateDirectConnectGatewayAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDirectConnectGatewayAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.direct_connect_gateway_attachments.update_direct_connect_gateway_attachment(
        "some example string"
    )
    # TODO: Handle 'response' of type UpdateDirectConnectGatewayAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDirectConnectGatewayAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attachment_id</code> | <code>str</code> | The ID of the Direct Connect gateway attachment for the updated edge locations. |
| <code>body</code> | <code>[DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachment](amazon_cloud_wan/models/direct_connect_gateway_attachments_request_update_direct_connect_gateway_attachment.py) \| [DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachmentDict](amazon_cloud_wan/models/direct_connect_gateway_attachments_request_update_direct_connect_gateway_attachment.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateDirectConnectGatewayAttachmentResponse](amazon_cloud_wan/models/update_direct_connect_gateway_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[UpdateDirectConnectGatewayAttachmentErrorBody](amazon_cloud_wan/errors/update_direct_connect_gateway_attachment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## GlobalNetworks

> Source: [GlobalNetworks](amazon_cloud_wan/apis/global_networks.py)

<details>
<summary><code>def create_global_network(*, body: GlobalNetworksRequest | GlobalNetworksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateGlobalNetworkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new, empty global network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.global_networks.create_global_network()
    # TODO: Handle 'response' of type CreateGlobalNetworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGlobalNetworkErrorBody
```

**Async**

```python
try:
    response = await async_client.global_networks.create_global_network()
    # TODO: Handle 'response' of type CreateGlobalNetworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGlobalNetworkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GlobalNetworksRequest](amazon_cloud_wan/models/global_networks_request.py) \| [GlobalNetworksRequestDict](amazon_cloud_wan/models/global_networks_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateGlobalNetworkResponse](amazon_cloud_wan/models/create_global_network_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[CreateGlobalNetworkErrorBody](amazon_cloud_wan/errors/create_global_network_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_global_network(global_network_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteGlobalNetworkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing global network. You must first delete all global network objects (devices, links, and sites), deregister all transit gateways, and delete any core networks.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.global_networks.delete_global_network("some example string")
    # TODO: Handle 'response' of type DeleteGlobalNetworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGlobalNetworkErrorBody
```

**Async**

```python
try:
    response = await async_client.global_networks.delete_global_network("some example string")
    # TODO: Handle 'response' of type DeleteGlobalNetworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGlobalNetworkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteGlobalNetworkResponse](amazon_cloud_wan/models/delete_global_network_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DeleteGlobalNetworkErrorBody](amazon_cloud_wan/errors/delete_global_network_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_global_networks(*, global_network_ids: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeGlobalNetworksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes one or more global networks. By default, all global networks are described. To describe the objects in your global network, you must use the appropriate Get* action. For example, to list the transit gateways in your global network, use GetTransitGatewayRegistrations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.global_networks.describe_global_networks()
    # TODO: Handle 'response' of type DescribeGlobalNetworksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeGlobalNetworksErrorBody
```

**Async**

```python
try:
    response = await async_client.global_networks.describe_global_networks()
    # TODO: Handle 'response' of type DescribeGlobalNetworksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeGlobalNetworksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_ids</code> | <code>list&#91;str&#93; \| None</code> | The IDs of one or more global networks. The maximum is 10.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeGlobalNetworksResponse](amazon_cloud_wan/models/describe_global_networks_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DescribeGlobalNetworksErrorBody](amazon_cloud_wan/errors/describe_global_networks_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_global_network(global_network_id: str, *, body: GlobalNetworksRequestUpdateGlobalNetwork | GlobalNetworksRequestUpdateGlobalNetworkDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateGlobalNetworkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing global network. To remove information for any of the parameters, specify an empty string.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.global_networks.update_global_network("some example string")
    # TODO: Handle 'response' of type UpdateGlobalNetworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateGlobalNetworkErrorBody
```

**Async**

```python
try:
    response = await async_client.global_networks.update_global_network("some example string")
    # TODO: Handle 'response' of type UpdateGlobalNetworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateGlobalNetworkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of your global network. |
| <code>body</code> | <code>[GlobalNetworksRequestUpdateGlobalNetwork](amazon_cloud_wan/models/global_networks_request_update_global_network.py) \| [GlobalNetworksRequestUpdateGlobalNetworkDict](amazon_cloud_wan/models/global_networks_request_update_global_network.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateGlobalNetworkResponse](amazon_cloud_wan/models/update_global_network_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[UpdateGlobalNetworkErrorBody](amazon_cloud_wan/errors/update_global_network_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LinkAssociations

> Source: [LinkAssociations](amazon_cloud_wan/apis/link_associations.py)

<details>
<summary><code>def associate_link(global_network_id: str, *, body: GlobalNetworksLinkAssociationsRequest | GlobalNetworksLinkAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AssociateLinkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a link to a device. A device can be associated to multiple links and a link can be associated to multiple devices. The device and link must be in the same global network and the same site.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.link_associations.associate_link("some example string")
    # TODO: Handle 'response' of type AssociateLinkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateLinkErrorBody
```

**Async**

```python
try:
    response = await async_client.link_associations.associate_link("some example string")
    # TODO: Handle 'response' of type AssociateLinkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>body</code> | <code>[GlobalNetworksLinkAssociationsRequest](amazon_cloud_wan/models/global_networks_link_associations_request.py) \| [GlobalNetworksLinkAssociationsRequestDict](amazon_cloud_wan/models/global_networks_link_associations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AssociateLinkResponse](amazon_cloud_wan/models/associate_link_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[AssociateLinkErrorBody](amazon_cloud_wan/errors/associate_link_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_link(global_network_id: str, device_id: str, link_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DisassociateLinkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates an existing device from a link. You must first disassociate any customer gateways that are associated with the link.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.link_associations.disassociate_link(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DisassociateLinkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateLinkErrorBody
```

**Async**

```python
try:
    response = await async_client.link_associations.disassociate_link(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DisassociateLinkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>device_id</code> | <code>str</code> | The ID of the device. |
| <code>link_id</code> | <code>str</code> | The ID of the link. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DisassociateLinkResponse](amazon_cloud_wan/models/disassociate_link_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DisassociateLinkErrorBody](amazon_cloud_wan/errors/disassociate_link_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_link_associations(global_network_id: str, *, device_id: str | None = None, link_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetLinkAssociationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the link associations for a device or a link. Either the device ID or the link ID must be specified.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.link_associations.get_link_associations("some example string")
    # TODO: Handle 'response' of type GetLinkAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLinkAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.link_associations.get_link_associations("some example string")
    # TODO: Handle 'response' of type GetLinkAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLinkAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>device_id</code> | <code>str \| None</code> | The ID of the device.<br>**Default**: <code>None</code> |
| <code>link_id</code> | <code>str \| None</code> | The ID of the link.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetLinkAssociationsResponse](amazon_cloud_wan/models/get_link_associations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetLinkAssociationsErrorBody](amazon_cloud_wan/errors/get_link_associations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Links

> Source: [Links](amazon_cloud_wan/apis/links.py)

<details>
<summary><code>def create_link(global_network_id: str, *, body: GlobalNetworksLinksRequest | GlobalNetworksLinksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateLinkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new link for a specified site.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.links.create_link("some example string")
    # TODO: Handle 'response' of type CreateLinkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLinkErrorBody
```

**Async**

```python
try:
    response = await async_client.links.create_link("some example string")
    # TODO: Handle 'response' of type CreateLinkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>body</code> | <code>[GlobalNetworksLinksRequest](amazon_cloud_wan/models/global_networks_links_request.py) \| [GlobalNetworksLinksRequestDict](amazon_cloud_wan/models/global_networks_links_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateLinkResponse](amazon_cloud_wan/models/create_link_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[CreateLinkErrorBody](amazon_cloud_wan/errors/create_link_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_link(global_network_id: str, link_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteLinkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing link. You must first disassociate the link from any devices and customer gateways.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.links.delete_link("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteLinkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLinkErrorBody
```

**Async**

```python
try:
    response = await async_client.links.delete_link("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteLinkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>link_id</code> | <code>str</code> | The ID of the link. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteLinkResponse](amazon_cloud_wan/models/delete_link_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DeleteLinkErrorBody](amazon_cloud_wan/errors/delete_link_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_links(global_network_id: str, *, link_ids: list[str] | None = None, site_id: str | None = None, type_: str | None = None, provider: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetLinksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about one or more links in a specified global network. If you specify the site ID, you cannot specify the type or provider in the same request. You can specify the type and provider in the same request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.links.get_links("some example string")
    # TODO: Handle 'response' of type GetLinksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLinksErrorBody
```

**Async**

```python
try:
    response = await async_client.links.get_links("some example string")
    # TODO: Handle 'response' of type GetLinksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLinksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>link_ids</code> | <code>list&#91;str&#93; \| None</code> | One or more link IDs. The maximum is 10.<br>**Default**: <code>None</code> |
| <code>site_id</code> | <code>str \| None</code> | The ID of the site.<br>**Default**: <code>None</code> |
| <code>type_</code> | <code>str \| None</code> | The link type.<br>**Default**: <code>None</code> |
| <code>provider</code> | <code>str \| None</code> | The link provider.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetLinksResponse](amazon_cloud_wan/models/get_links_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetLinksErrorBody](amazon_cloud_wan/errors/get_links_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_link(global_network_id: str, link_id: str, *, body: GlobalNetworksLinksRequestUpdateLink | GlobalNetworksLinksRequestUpdateLinkDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateLinkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the details for an existing link. To remove information for any of the parameters, specify an empty string.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.links.update_link("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateLinkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLinkErrorBody
```

**Async**

```python
try:
    response = await async_client.links.update_link("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateLinkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>link_id</code> | <code>str</code> | The ID of the link. |
| <code>body</code> | <code>[GlobalNetworksLinksRequestUpdateLink](amazon_cloud_wan/models/global_networks_links_request_update_link.py) \| [GlobalNetworksLinksRequestUpdateLinkDict](amazon_cloud_wan/models/global_networks_links_request_update_link.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateLinkResponse](amazon_cloud_wan/models/update_link_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[UpdateLinkErrorBody](amazon_cloud_wan/errors/update_link_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_cloud_wan/apis/operations.py)

<details>
<summary><code>def accept_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> AcceptAttachmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts a core network attachment request. Once the attachment request is accepted by a core network owner, the attachment is created and connected to a core network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.accept_attachment("some example string")
    # TODO: Handle 'response' of type AcceptAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.accept_attachment("some example string")
    # TODO: Handle 'response' of type AcceptAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attachment_id</code> | <code>str</code> | The ID of the attachment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AcceptAttachmentResponse](amazon_cloud_wan/models/accept_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[AcceptAttachmentErrorBody](amazon_cloud_wan/errors/accept_attachment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_connect_attachment(*, body: ConnectAttachmentsRequest | ConnectAttachmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateConnectAttachmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a core network Connect attachment from a specified core network attachment. A core network Connect attachment is a GRE-based tunnel attachment that you can use to establish a connection between a core network and an appliance. A core network Connect attachment uses an existing VPC attachment as the underlying transport mechanism.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.create_connect_attachment()
    # TODO: Handle 'response' of type CreateConnectAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConnectAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_connect_attachment()
    # TODO: Handle 'response' of type CreateConnectAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConnectAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ConnectAttachmentsRequest](amazon_cloud_wan/models/connect_attachments_request.py) \| [ConnectAttachmentsRequestDict](amazon_cloud_wan/models/connect_attachments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateConnectAttachmentResponse](amazon_cloud_wan/models/create_connect_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[CreateConnectAttachmentErrorBody](amazon_cloud_wan/errors/create_connect_attachment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_core_network_prefix_list_association(*, body: PrefixListRequest | PrefixListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateCoreNetworkPrefixListAssociationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an association between a core network and a prefix list for routing control.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.create_core_network_prefix_list_association()
    # TODO: Handle 'response' of type CreateCoreNetworkPrefixListAssociationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCoreNetworkPrefixListAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_core_network_prefix_list_association()
    # TODO: Handle 'response' of type CreateCoreNetworkPrefixListAssociationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCoreNetworkPrefixListAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PrefixListRequest](amazon_cloud_wan/models/prefix_list_request.py) \| [PrefixListRequestDict](amazon_cloud_wan/models/prefix_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateCoreNetworkPrefixListAssociationResponse](amazon_cloud_wan/models/create_core_network_prefix_list_association_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[CreateCoreNetworkPrefixListAssociationErrorBody](amazon_cloud_wan/errors/create_core_network_prefix_list_association_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_site_to_site_vpn_attachment(*, body: SiteToSiteVpnAttachmentsRequest | SiteToSiteVpnAttachmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateSiteToSiteVpnAttachmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon Web Services site-to-site VPN attachment on an edge location of a core network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.create_site_to_site_vpn_attachment()
    # TODO: Handle 'response' of type CreateSiteToSiteVpnAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSiteToSiteVpnAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_site_to_site_vpn_attachment()
    # TODO: Handle 'response' of type CreateSiteToSiteVpnAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSiteToSiteVpnAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SiteToSiteVpnAttachmentsRequest](amazon_cloud_wan/models/site_to_site_vpn_attachments_request.py) \| [SiteToSiteVpnAttachmentsRequestDict](amazon_cloud_wan/models/site_to_site_vpn_attachments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateSiteToSiteVpnAttachmentResponse](amazon_cloud_wan/models/create_site_to_site_vpn_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[CreateSiteToSiteVpnAttachmentErrorBody](amazon_cloud_wan/errors/create_site_to_site_vpn_attachment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_transit_gateway_peering(*, body: TransitGatewayPeeringsRequest | TransitGatewayPeeringsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateTransitGatewayPeeringResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transit gateway peering connection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.create_transit_gateway_peering()
    # TODO: Handle 'response' of type CreateTransitGatewayPeeringResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTransitGatewayPeeringErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_transit_gateway_peering()
    # TODO: Handle 'response' of type CreateTransitGatewayPeeringResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTransitGatewayPeeringErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TransitGatewayPeeringsRequest](amazon_cloud_wan/models/transit_gateway_peerings_request.py) \| [TransitGatewayPeeringsRequestDict](amazon_cloud_wan/models/transit_gateway_peerings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateTransitGatewayPeeringResponse](amazon_cloud_wan/models/create_transit_gateway_peering_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[CreateTransitGatewayPeeringErrorBody](amazon_cloud_wan/errors/create_transit_gateway_peering_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_transit_gateway_route_table_attachment(*, body: TransitGatewayRouteTableAttachmentsRequest | TransitGatewayRouteTableAttachmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateTransitGatewayRouteTableAttachmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transit gateway route table attachment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.create_transit_gateway_route_table_attachment()
    # TODO: Handle 'response' of type CreateTransitGatewayRouteTableAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTransitGatewayRouteTableAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_transit_gateway_route_table_attachment()
    # TODO: Handle 'response' of type CreateTransitGatewayRouteTableAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTransitGatewayRouteTableAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TransitGatewayRouteTableAttachmentsRequest](amazon_cloud_wan/models/transit_gateway_route_table_attachments_request.py) \| [TransitGatewayRouteTableAttachmentsRequestDict](amazon_cloud_wan/models/transit_gateway_route_table_attachments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateTransitGatewayRouteTableAttachmentResponse](amazon_cloud_wan/models/create_transit_gateway_route_table_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[CreateTransitGatewayRouteTableAttachmentErrorBody](amazon_cloud_wan/errors/create_transit_gateway_route_table_attachment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteAttachmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an attachment. Supports all attachment types.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.delete_attachment("some example string")
    # TODO: Handle 'response' of type DeleteAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_attachment("some example string")
    # TODO: Handle 'response' of type DeleteAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attachment_id</code> | <code>str</code> | The ID of the attachment to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteAttachmentResponse](amazon_cloud_wan/models/delete_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DeleteAttachmentErrorBody](amazon_cloud_wan/errors/delete_attachment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_core_network_policy_version(core_network_id: str, policy_version_id: int, *, request_options: RequestOptionsOrDict | None = None) -> DeleteCoreNetworkPolicyVersionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a policy version from a core network. You can't delete the current LIVE policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.delete_core_network_policy_version("some example string", 1)
    # TODO: Handle 'response' of type DeleteCoreNetworkPolicyVersionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCoreNetworkPolicyVersionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_core_network_policy_version("some example string", 1)
    # TODO: Handle 'response' of type DeleteCoreNetworkPolicyVersionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCoreNetworkPolicyVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The ID of a core network for the deleted policy. |
| <code>policy_version_id</code> | <code>int</code> | The version ID of the deleted policy. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteCoreNetworkPolicyVersionResponse](amazon_cloud_wan/models/delete_core_network_policy_version_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DeleteCoreNetworkPolicyVersionErrorBody](amazon_cloud_wan/errors/delete_core_network_policy_version_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_peering(peering_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeletePeeringResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing peering connection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.delete_peering("some example string")
    # TODO: Handle 'response' of type DeletePeeringResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePeeringErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_peering("some example string")
    # TODO: Handle 'response' of type DeletePeeringResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePeeringErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>peering_id</code> | <code>str</code> | The ID of the peering connection to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeletePeeringResponse](amazon_cloud_wan/models/delete_peering_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DeletePeeringErrorBody](amazon_cloud_wan/errors/delete_peering_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def execute_core_network_change_set(core_network_id: str, policy_version_id: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Executes a change set on your core network. Deploys changes globally based on the policy submitted..

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.execute_core_network_change_set("some example string", 1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ExecuteCoreNetworkChangeSetErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.execute_core_network_change_set("some example string", 1)
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ExecuteCoreNetworkChangeSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The ID of a core network. |
| <code>policy_version_id</code> | <code>int</code> | The ID of the policy version. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[ExecuteCoreNetworkChangeSetErrorBody](amazon_cloud_wan/errors/execute_core_network_change_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_connect_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetConnectAttachmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a core network Connect attachment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_connect_attachment("some example string")
    # TODO: Handle 'response' of type GetConnectAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConnectAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_connect_attachment("some example string")
    # TODO: Handle 'response' of type GetConnectAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConnectAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attachment_id</code> | <code>str</code> | The ID of the attachment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetConnectAttachmentResponse](amazon_cloud_wan/models/get_connect_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetConnectAttachmentErrorBody](amazon_cloud_wan/errors/get_connect_attachment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_core_network_change_events(core_network_id: str, policy_version_id: int, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetCoreNetworkChangeEventsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a core network change event.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_core_network_change_events("some example string", 1)
    # TODO: Handle 'response' of type GetCoreNetworkChangeEventsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCoreNetworkChangeEventsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_core_network_change_events("some example string", 1)
    # TODO: Handle 'response' of type GetCoreNetworkChangeEventsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCoreNetworkChangeEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The ID of a core network. |
| <code>policy_version_id</code> | <code>int</code> | The ID of the policy version. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetCoreNetworkChangeEventsResponse](amazon_cloud_wan/models/get_core_network_change_events_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetCoreNetworkChangeEventsErrorBody](amazon_cloud_wan/errors/get_core_network_change_events_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_core_network_change_set(core_network_id: str, policy_version_id: int, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetCoreNetworkChangeSetResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a change set between the LIVE core network policy and a submitted policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_core_network_change_set("some example string", 1)
    # TODO: Handle 'response' of type GetCoreNetworkChangeSetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCoreNetworkChangeSetErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_core_network_change_set("some example string", 1)
    # TODO: Handle 'response' of type GetCoreNetworkChangeSetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCoreNetworkChangeSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The ID of a core network. |
| <code>policy_version_id</code> | <code>int</code> | The ID of the policy version. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetCoreNetworkChangeSetResponse](amazon_cloud_wan/models/get_core_network_change_set_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetCoreNetworkChangeSetErrorBody](amazon_cloud_wan/errors/get_core_network_change_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_core_network_policy(core_network_id: str, *, policy_version_id: int | None = None, alias: AliasGetCoreNetworkPolicyOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> GetCoreNetworkPolicyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details about a core network policy. You can get details about your current live policy or any previous policy version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_core_network_policy("some example string")
    # TODO: Handle 'response' of type GetCoreNetworkPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCoreNetworkPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_core_network_policy("some example string")
    # TODO: Handle 'response' of type GetCoreNetworkPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCoreNetworkPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The ID of a core network. |
| <code>policy_version_id</code> | <code>int \| None</code> | The ID of a core network policy version.<br>**Default**: <code>None</code> |
| <code>alias</code> | <code>[AliasGetCoreNetworkPolicyOrStr](amazon_cloud_wan/models/enums/alias_get_core_network_policy.py) \| None</code> | The alias of a core network policy<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetCoreNetworkPolicyResponse](amazon_cloud_wan/models/get_core_network_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetCoreNetworkPolicyErrorBody](amazon_cloud_wan/errors/get_core_network_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_network_resource_counts(global_network_id: str, *, resource_type: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetNetworkResourceCountsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the count of network resources, by resource type, for the specified global network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_network_resource_counts("some example string")
    # TODO: Handle 'response' of type GetNetworkResourceCountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkResourceCountsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_network_resource_counts("some example string")
    # TODO: Handle 'response' of type GetNetworkResourceCountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkResourceCountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>resource_type</code> | <code>str \| None</code> | The resource type. The following are the supported resource types for Direct Connect: dxcon dx-gateway dx-vif The following are the supported resource types for Network Manager: attachment connect-peer connection core-network device link peering site The following are the supported resource types for Amazon VPC: customer-gateway transit-gateway transit-gateway-attachment transit-gateway-connect-peer transit-gateway-route-table vpn-connection<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetNetworkResourceCountsResponse](amazon_cloud_wan/models/get_network_resource_counts_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetNetworkResourceCountsErrorBody](amazon_cloud_wan/errors/get_network_resource_counts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_network_resource_relationships(global_network_id: str, *, core_network_id: str | None = None, registered_gateway_arn: str | None = None, aws_region: str | None = None, account_id: str | None = None, resource_type: str | None = None, resource_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetNetworkResourceRelationshipsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the network resource relationships for the specified global network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_network_resource_relationships("some example string")
    # TODO: Handle 'response' of type GetNetworkResourceRelationshipsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkResourceRelationshipsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_network_resource_relationships("some example string")
    # TODO: Handle 'response' of type GetNetworkResourceRelationshipsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkResourceRelationshipsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>core_network_id</code> | <code>str \| None</code> | The ID of a core network.<br>**Default**: <code>None</code> |
| <code>registered_gateway_arn</code> | <code>str \| None</code> | The ARN of the registered gateway.<br>**Default**: <code>None</code> |
| <code>aws_region</code> | <code>str \| None</code> | The Amazon Web Services Region.<br>**Default**: <code>None</code> |
| <code>account_id</code> | <code>str \| None</code> | The Amazon Web Services account ID.<br>**Default**: <code>None</code> |
| <code>resource_type</code> | <code>str \| None</code> | The resource type. The following are the supported resource types for Direct Connect: dxcon dx-gateway dx-vif The following are the supported resource types for Network Manager: attachment connect-peer connection core-network device link peering site The following are the supported resource types for Amazon VPC: customer-gateway transit-gateway transit-gateway-attachment transit-gateway-connect-peer transit-gateway-route-table vpn-connection<br>**Default**: <code>None</code> |
| <code>resource_arn</code> | <code>str \| None</code> | The ARN of the gateway.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetNetworkResourceRelationshipsResponse](amazon_cloud_wan/models/get_network_resource_relationships_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetNetworkResourceRelationshipsErrorBody](amazon_cloud_wan/errors/get_network_resource_relationships_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_network_resources(global_network_id: str, *, core_network_id: str | None = None, registered_gateway_arn: str | None = None, aws_region: str | None = None, account_id: str | None = None, resource_type: str | None = None, resource_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetNetworkResourcesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the network resources for the specified global network. The results include information from the corresponding Describe call for the resource, minus any sensitive information such as pre-shared keys.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_network_resources("some example string")
    # TODO: Handle 'response' of type GetNetworkResourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkResourcesErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_network_resources("some example string")
    # TODO: Handle 'response' of type GetNetworkResourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>core_network_id</code> | <code>str \| None</code> | The ID of a core network.<br>**Default**: <code>None</code> |
| <code>registered_gateway_arn</code> | <code>str \| None</code> | The ARN of the gateway.<br>**Default**: <code>None</code> |
| <code>aws_region</code> | <code>str \| None</code> | The Amazon Web Services Region.<br>**Default**: <code>None</code> |
| <code>account_id</code> | <code>str \| None</code> | The Amazon Web Services account ID.<br>**Default**: <code>None</code> |
| <code>resource_type</code> | <code>str \| None</code> | The resource type. The following are the supported resource types for Direct Connect: dxcon dx-gateway dx-vif The following are the supported resource types for Network Manager: attachment connect-peer connection core-network device link peering site The following are the supported resource types for Amazon VPC: customer-gateway transit-gateway transit-gateway-attachment transit-gateway-connect-peer transit-gateway-route-table vpn-connection<br>**Default**: <code>None</code> |
| <code>resource_arn</code> | <code>str \| None</code> | The ARN of the resource.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetNetworkResourcesResponse](amazon_cloud_wan/models/get_network_resources_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetNetworkResourcesErrorBody](amazon_cloud_wan/errors/get_network_resources_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_network_routes(global_network_id: str, *, body: GlobalNetworksNetworkRoutesRequest | GlobalNetworksNetworkRoutesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetNetworkRoutesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the network routes of the specified global network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_network_routes("some example string")
    # TODO: Handle 'response' of type GetNetworkRoutesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkRoutesErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_network_routes("some example string")
    # TODO: Handle 'response' of type GetNetworkRoutesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkRoutesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>body</code> | <code>[GlobalNetworksNetworkRoutesRequest](amazon_cloud_wan/models/global_networks_network_routes_request.py) \| [GlobalNetworksNetworkRoutesRequestDict](amazon_cloud_wan/models/global_networks_network_routes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetNetworkRoutesResponse](amazon_cloud_wan/models/get_network_routes_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetNetworkRoutesErrorBody](amazon_cloud_wan/errors/get_network_routes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_network_telemetry(global_network_id: str, *, core_network_id: str | None = None, registered_gateway_arn: str | None = None, aws_region: str | None = None, account_id: str | None = None, resource_type: str | None = None, resource_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetNetworkTelemetryResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the network telemetry of the specified global network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_network_telemetry("some example string")
    # TODO: Handle 'response' of type GetNetworkTelemetryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkTelemetryErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_network_telemetry("some example string")
    # TODO: Handle 'response' of type GetNetworkTelemetryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkTelemetryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>core_network_id</code> | <code>str \| None</code> | The ID of a core network.<br>**Default**: <code>None</code> |
| <code>registered_gateway_arn</code> | <code>str \| None</code> | The ARN of the gateway.<br>**Default**: <code>None</code> |
| <code>aws_region</code> | <code>str \| None</code> | The Amazon Web Services Region.<br>**Default**: <code>None</code> |
| <code>account_id</code> | <code>str \| None</code> | The Amazon Web Services account ID.<br>**Default**: <code>None</code> |
| <code>resource_type</code> | <code>str \| None</code> | The resource type. The following are the supported resource types: connect-peer transit-gateway-connect-peer vpn-connection<br>**Default**: <code>None</code> |
| <code>resource_arn</code> | <code>str \| None</code> | The ARN of the resource.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetNetworkTelemetryResponse](amazon_cloud_wan/models/get_network_telemetry_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetNetworkTelemetryErrorBody](amazon_cloud_wan/errors/get_network_telemetry_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_route_analysis(global_network_id: str, route_analysis_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetRouteAnalysisResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified route analysis.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_route_analysis("some example string", "some example string")
    # TODO: Handle 'response' of type GetRouteAnalysisResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRouteAnalysisErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_route_analysis("some example string", "some example string")
    # TODO: Handle 'response' of type GetRouteAnalysisResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRouteAnalysisErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>route_analysis_id</code> | <code>str</code> | The ID of the route analysis. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetRouteAnalysisResponse](amazon_cloud_wan/models/get_route_analysis_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetRouteAnalysisErrorBody](amazon_cloud_wan/errors/get_route_analysis_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_site_to_site_vpn_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetSiteToSiteVpnAttachmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a site-to-site VPN attachment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_site_to_site_vpn_attachment("some example string")
    # TODO: Handle 'response' of type GetSiteToSiteVpnAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSiteToSiteVpnAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_site_to_site_vpn_attachment("some example string")
    # TODO: Handle 'response' of type GetSiteToSiteVpnAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSiteToSiteVpnAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attachment_id</code> | <code>str</code> | The ID of the attachment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetSiteToSiteVpnAttachmentResponse](amazon_cloud_wan/models/get_site_to_site_vpn_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetSiteToSiteVpnAttachmentErrorBody](amazon_cloud_wan/errors/get_site_to_site_vpn_attachment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_transit_gateway_peering(peering_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetTransitGatewayPeeringResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a transit gateway peer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_transit_gateway_peering("some example string")
    # TODO: Handle 'response' of type GetTransitGatewayPeeringResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTransitGatewayPeeringErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_transit_gateway_peering("some example string")
    # TODO: Handle 'response' of type GetTransitGatewayPeeringResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTransitGatewayPeeringErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>peering_id</code> | <code>str</code> | The ID of the peering request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetTransitGatewayPeeringResponse](amazon_cloud_wan/models/get_transit_gateway_peering_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetTransitGatewayPeeringErrorBody](amazon_cloud_wan/errors/get_transit_gateway_peering_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_transit_gateway_route_table_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetTransitGatewayRouteTableAttachmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a transit gateway route table attachment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_transit_gateway_route_table_attachment("some example string")
    # TODO: Handle 'response' of type GetTransitGatewayRouteTableAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTransitGatewayRouteTableAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_transit_gateway_route_table_attachment("some example string")
    # TODO: Handle 'response' of type GetTransitGatewayRouteTableAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTransitGatewayRouteTableAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attachment_id</code> | <code>str</code> | The ID of the transit gateway route table attachment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetTransitGatewayRouteTableAttachmentResponse](amazon_cloud_wan/models/get_transit_gateway_route_table_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetTransitGatewayRouteTableAttachmentErrorBody](amazon_cloud_wan/errors/get_transit_gateway_route_table_attachment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_attachment_nat_configurations(*, body: NatConfigurationsRequest | NatConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAttachmentNatConfigurationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the NAT configurations of core network attachments. You must specify either a core network ID or an attachment ID. Only the core network owner can list NAT configurations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_attachment_nat_configurations()
    # TODO: Handle 'response' of type ListAttachmentNatConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAttachmentNatConfigurationsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_attachment_nat_configurations()
    # TODO: Handle 'response' of type ListAttachmentNatConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAttachmentNatConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NatConfigurationsRequest](amazon_cloud_wan/models/nat_configurations_request.py) \| [NatConfigurationsRequestDict](amazon_cloud_wan/models/nat_configurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListAttachmentNatConfigurationsResponse](amazon_cloud_wan/models/list_attachment_nat_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[ListAttachmentNatConfigurationsErrorBody](amazon_cloud_wan/errors/list_attachment_nat_configurations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_attachment_routing_policy_associations(core_network_id: str, *, attachment_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAttachmentRoutingPolicyAssociationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the routing policy associations for attachments in a core network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_attachment_routing_policy_associations("some example string")
    # TODO: Handle 'response' of type ListAttachmentRoutingPolicyAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAttachmentRoutingPolicyAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_attachment_routing_policy_associations("some example string")
    # TODO: Handle 'response' of type ListAttachmentRoutingPolicyAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAttachmentRoutingPolicyAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The ID of the core network to list attachment routing policy associations for. |
| <code>attachment_id</code> | <code>str \| None</code> | The ID of a specific attachment to filter the routing policy associations.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in a single page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListAttachmentRoutingPolicyAssociationsResponse](amazon_cloud_wan/models/list_attachment_routing_policy_associations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[ListAttachmentRoutingPolicyAssociationsErrorBody](amazon_cloud_wan/errors/list_attachment_routing_policy_associations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_attachments(*, core_network_id: str | None = None, attachment_type: AttachmentTypeListAttachmentsOrStr | None = None, edge_location: str | None = None, state: StateListAttachmentsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAttachmentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of core network attachments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_attachments()
    # TODO: Handle 'response' of type ListAttachmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAttachmentsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_attachments()
    # TODO: Handle 'response' of type ListAttachmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAttachmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str \| None</code> | The ID of a core network.<br>**Default**: <code>None</code> |
| <code>attachment_type</code> | <code>[AttachmentTypeListAttachmentsOrStr](amazon_cloud_wan/models/enums/attachment_type_list_attachments.py) \| None</code> | The type of attachment.<br>**Default**: <code>None</code> |
| <code>edge_location</code> | <code>str \| None</code> | The Region where the edge is located.<br>**Default**: <code>None</code> |
| <code>state</code> | <code>[StateListAttachmentsOrStr](amazon_cloud_wan/models/enums/state_list_attachments.py) \| None</code> | The state of the attachment.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListAttachmentsResponse](amazon_cloud_wan/models/list_attachments_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[ListAttachmentsErrorBody](amazon_cloud_wan/errors/list_attachments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_core_network_policy_versions(core_network_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCoreNetworkPolicyVersionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of core network policy versions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_core_network_policy_versions("some example string")
    # TODO: Handle 'response' of type ListCoreNetworkPolicyVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCoreNetworkPolicyVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_core_network_policy_versions("some example string")
    # TODO: Handle 'response' of type ListCoreNetworkPolicyVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCoreNetworkPolicyVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The ID of a core network. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListCoreNetworkPolicyVersionsResponse](amazon_cloud_wan/models/list_core_network_policy_versions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[ListCoreNetworkPolicyVersionsErrorBody](amazon_cloud_wan/errors/list_core_network_policy_versions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_core_network_prefix_list_associations(core_network_id: str, *, prefix_list_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCoreNetworkPrefixListAssociationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the prefix list associations for a core network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_core_network_prefix_list_associations("some example string")
    # TODO: Handle 'response' of type ListCoreNetworkPrefixListAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCoreNetworkPrefixListAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_core_network_prefix_list_associations("some example string")
    # TODO: Handle 'response' of type ListCoreNetworkPrefixListAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCoreNetworkPrefixListAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The ID of the core network to list prefix list associations for. |
| <code>prefix_list_arn</code> | <code>str \| None</code> | The ARN of a specific prefix list to filter the associations.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in a single page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListCoreNetworkPrefixListAssociationsResponse](amazon_cloud_wan/models/list_core_network_prefix_list_associations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[ListCoreNetworkPrefixListAssociationsErrorBody](amazon_cloud_wan/errors/list_core_network_prefix_list_associations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_core_network_routing_information(core_network_id: str, *, max_results: int | None = None, next_token: str | None = None, body: CoreNetworksCoreNetworkRoutingInformationRequest | CoreNetworksCoreNetworkRoutingInformationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCoreNetworkRoutingInformationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists routing information for a core network, including routes and their attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_core_network_routing_information("some example string")
    # TODO: Handle 'response' of type ListCoreNetworkRoutingInformationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCoreNetworkRoutingInformationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_core_network_routing_information("some example string")
    # TODO: Handle 'response' of type ListCoreNetworkRoutingInformationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCoreNetworkRoutingInformationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The ID of the core network to retrieve routing information for. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of routing information entries to return in a single page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[CoreNetworksCoreNetworkRoutingInformationRequest](amazon_cloud_wan/models/core_networks_core_network_routing_information_request.py) \| [CoreNetworksCoreNetworkRoutingInformationRequestDict](amazon_cloud_wan/models/core_networks_core_network_routing_information_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListCoreNetworkRoutingInformationResponse](amazon_cloud_wan/models/list_core_network_routing_information_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[ListCoreNetworkRoutingInformationErrorBody](amazon_cloud_wan/errors/list_core_network_routing_information_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_organization_service_access_status(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListOrganizationServiceAccessStatusResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the status of the Service Linked Role (SLR) deployment for the accounts in a given Amazon Web Services Organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_organization_service_access_status()
    # TODO: Handle 'response' of type ListOrganizationServiceAccessStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.operations.list_organization_service_access_status()
    # TODO: Handle 'response' of type ListOrganizationServiceAccessStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListOrganizationServiceAccessStatusResponse](amazon_cloud_wan/models/list_organization_service_access_status_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[RawError](amazon_cloud_wan/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_peerings(*, core_network_id: str | None = None, peering_type: PeeringTypeListPeeringsOrStr | None = None, edge_location: str | None = None, state: StateListPeeringsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPeeringsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the peerings for a core network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_peerings()
    # TODO: Handle 'response' of type ListPeeringsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPeeringsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_peerings()
    # TODO: Handle 'response' of type ListPeeringsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPeeringsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str \| None</code> | The ID of a core network.<br>**Default**: <code>None</code> |
| <code>peering_type</code> | <code>[PeeringTypeListPeeringsOrStr](amazon_cloud_wan/models/enums/peering_type_list_peerings.py) \| None</code> | Returns a list of a peering requests.<br>**Default**: <code>None</code> |
| <code>edge_location</code> | <code>str \| None</code> | Returns a list edge locations for the<br>**Default**: <code>None</code> |
| <code>state</code> | <code>[StateListPeeringsOrStr](amazon_cloud_wan/models/enums/state_list_peerings.py) \| None</code> | Returns a list of the peering request states.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListPeeringsResponse](amazon_cloud_wan/models/list_peerings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[ListPeeringsErrorBody](amazon_cloud_wan/errors/list_peerings_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_attachment_routing_policy_label(*, body: RoutingPolicyLabelRequest | RoutingPolicyLabelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutAttachmentRoutingPolicyLabelResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies a routing policy label to an attachment for traffic routing decisions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.put_attachment_routing_policy_label()
    # TODO: Handle 'response' of type PutAttachmentRoutingPolicyLabelResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutAttachmentRoutingPolicyLabelErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.put_attachment_routing_policy_label()
    # TODO: Handle 'response' of type PutAttachmentRoutingPolicyLabelResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutAttachmentRoutingPolicyLabelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RoutingPolicyLabelRequest](amazon_cloud_wan/models/routing_policy_label_request.py) \| [RoutingPolicyLabelRequestDict](amazon_cloud_wan/models/routing_policy_label_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PutAttachmentRoutingPolicyLabelResponse](amazon_cloud_wan/models/put_attachment_routing_policy_label_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[PutAttachmentRoutingPolicyLabelErrorBody](amazon_cloud_wan/errors/put_attachment_routing_policy_label_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_core_network_policy(core_network_id: str, *, body: CoreNetworksCoreNetworkPolicyRequest | CoreNetworksCoreNetworkPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutCoreNetworkPolicyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new, immutable version of a core network policy. A subsequent change set is created showing the differences between the LIVE policy and the submitted policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.put_core_network_policy("some example string")
    # TODO: Handle 'response' of type PutCoreNetworkPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCoreNetworkPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.put_core_network_policy("some example string")
    # TODO: Handle 'response' of type PutCoreNetworkPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCoreNetworkPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The ID of a core network. |
| <code>body</code> | <code>[CoreNetworksCoreNetworkPolicyRequest](amazon_cloud_wan/models/core_networks_core_network_policy_request.py) \| [CoreNetworksCoreNetworkPolicyRequestDict](amazon_cloud_wan/models/core_networks_core_network_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PutCoreNetworkPolicyResponse](amazon_cloud_wan/models/put_core_network_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[PutCoreNetworkPolicyErrorBody](amazon_cloud_wan/errors/put_core_network_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CoreNetworkPolicyException](amazon_cloud_wan/models/core_network_policy_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reject_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> RejectAttachmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Rejects a core network attachment request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.reject_attachment("some example string")
    # TODO: Handle 'response' of type RejectAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RejectAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.reject_attachment("some example string")
    # TODO: Handle 'response' of type RejectAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RejectAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attachment_id</code> | <code>str</code> | The ID of the attachment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RejectAttachmentResponse](amazon_cloud_wan/models/reject_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[RejectAttachmentErrorBody](amazon_cloud_wan/errors/reject_attachment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_attachment_routing_policy_label(core_network_id: str, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> RemoveAttachmentRoutingPolicyLabelResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a routing policy label from an attachment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.remove_attachment_routing_policy_label("some example string", "some example string")
    # TODO: Handle 'response' of type RemoveAttachmentRoutingPolicyLabelResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveAttachmentRoutingPolicyLabelErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.remove_attachment_routing_policy_label(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type RemoveAttachmentRoutingPolicyLabelResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveAttachmentRoutingPolicyLabelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The ID of the core network containing the attachment. |
| <code>attachment_id</code> | <code>str</code> | The ID of the attachment to remove the routing policy label from. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RemoveAttachmentRoutingPolicyLabelResponse](amazon_cloud_wan/models/remove_attachment_routing_policy_label_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[RemoveAttachmentRoutingPolicyLabelErrorBody](amazon_cloud_wan/errors/remove_attachment_routing_policy_label_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def restore_core_network_policy_version(core_network_id: str, policy_version_id: int, *, request_options: RequestOptionsOrDict | None = None) -> RestoreCoreNetworkPolicyVersionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restores a previous policy version as a new, immutable version of a core network policy. A subsequent change set is created showing the differences between the LIVE policy and restored policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.restore_core_network_policy_version("some example string", 1)
    # TODO: Handle 'response' of type RestoreCoreNetworkPolicyVersionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RestoreCoreNetworkPolicyVersionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.restore_core_network_policy_version("some example string", 1)
    # TODO: Handle 'response' of type RestoreCoreNetworkPolicyVersionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RestoreCoreNetworkPolicyVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_network_id</code> | <code>str</code> | The ID of a core network. |
| <code>policy_version_id</code> | <code>int</code> | The ID of the policy version to restore. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RestoreCoreNetworkPolicyVersionResponse](amazon_cloud_wan/models/restore_core_network_policy_version_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[RestoreCoreNetworkPolicyVersionErrorBody](amazon_cloud_wan/errors/restore_core_network_policy_version_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_organization_service_access_update(*, body: OrganizationsServiceAccessRequest | OrganizationsServiceAccessRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartOrganizationServiceAccessUpdateResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables the Network Manager service for an Amazon Web Services Organization. This can only be called by a management account within the organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.start_organization_service_access_update()
    # TODO: Handle 'response' of type StartOrganizationServiceAccessUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartOrganizationServiceAccessUpdateErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.start_organization_service_access_update()
    # TODO: Handle 'response' of type StartOrganizationServiceAccessUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartOrganizationServiceAccessUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OrganizationsServiceAccessRequest](amazon_cloud_wan/models/organizations_service_access_request.py) \| [OrganizationsServiceAccessRequestDict](amazon_cloud_wan/models/organizations_service_access_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartOrganizationServiceAccessUpdateResponse](amazon_cloud_wan/models/start_organization_service_access_update_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[StartOrganizationServiceAccessUpdateErrorBody](amazon_cloud_wan/errors/start_organization_service_access_update_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_route_analysis(global_network_id: str, *, body: GlobalNetworksRouteAnalysesRequest | GlobalNetworksRouteAnalysesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartRouteAnalysisResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts analyzing the routing path between the specified source and destination. For more information, see Route Analyzer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.start_route_analysis("some example string")
    # TODO: Handle 'response' of type StartRouteAnalysisResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartRouteAnalysisErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.start_route_analysis("some example string")
    # TODO: Handle 'response' of type StartRouteAnalysisResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartRouteAnalysisErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>body</code> | <code>[GlobalNetworksRouteAnalysesRequest](amazon_cloud_wan/models/global_networks_route_analyses_request.py) \| [GlobalNetworksRouteAnalysesRequestDict](amazon_cloud_wan/models/global_networks_route_analyses_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartRouteAnalysisResponse](amazon_cloud_wan/models/start_route_analysis_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[StartRouteAnalysisErrorBody](amazon_cloud_wan/errors/start_route_analysis_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_attachment_nat_configuration(attachment_id: str, *, body: AttachmentsNatConfigurationRequest | AttachmentsNatConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateAttachmentNatConfigurationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the NAT configuration of a core network attachment. You can enable or disable NAT gateway support, specify whether the core network installs system routes for the NAT CIDR blocks, and replace the NAT rules of the attachment. Specify at least one of NatGatewaySupport, NatSystemRouteSupport, or NatGatewayRules. Only the core network owner can update the NAT configuration of an attachment. The attachment must be in the AVAILABLE, PENDING_ATTACHMENT_ACCEPTANCE, or PENDING_TAG_ACCEPTANCE state. Changes are applied asynchronously, and the attachment is in the UPDATING state while they are applied. If the attachment is pending acceptance, the NAT configuration is stored and is applied after the attachment is accepted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.update_attachment_nat_configuration("some example string")
    # TODO: Handle 'response' of type UpdateAttachmentNatConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAttachmentNatConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_attachment_nat_configuration("some example string")
    # TODO: Handle 'response' of type UpdateAttachmentNatConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAttachmentNatConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attachment_id</code> | <code>str</code> | The ID of the attachment to update the NAT configuration for. |
| <code>body</code> | <code>[AttachmentsNatConfigurationRequest](amazon_cloud_wan/models/attachments_nat_configuration_request.py) \| [AttachmentsNatConfigurationRequestDict](amazon_cloud_wan/models/attachments_nat_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateAttachmentNatConfigurationResponse](amazon_cloud_wan/models/update_attachment_nat_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[UpdateAttachmentNatConfigurationErrorBody](amazon_cloud_wan/errors/update_attachment_nat_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_network_resource_metadata(global_network_id: str, resource_arn: str, *, body: GlobalNetworksNetworkResourcesMetadataRequest | GlobalNetworksNetworkResourcesMetadataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateNetworkResourceMetadataResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the resource metadata for the specified global network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.update_network_resource_metadata("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateNetworkResourceMetadataResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateNetworkResourceMetadataErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_network_resource_metadata(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateNetworkResourceMetadataResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateNetworkResourceMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource. |
| <code>body</code> | <code>[GlobalNetworksNetworkResourcesMetadataRequest](amazon_cloud_wan/models/global_networks_network_resources_metadata_request.py) \| [GlobalNetworksNetworkResourcesMetadataRequestDict](amazon_cloud_wan/models/global_networks_network_resources_metadata_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateNetworkResourceMetadataResponse](amazon_cloud_wan/models/update_network_resource_metadata_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[UpdateNetworkResourceMetadataErrorBody](amazon_cloud_wan/errors/update_network_resource_metadata_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ResourcePolicy

> Source: [ResourcePolicy](amazon_cloud_wan/apis/resource_policy.py)

<details>
<summary><code>def delete_resource_policy(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a resource policy for the specified resource. This revokes the access of the principals specified in the resource policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.resource_policy.delete_resource_policy("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteResourcePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.resource_policy.delete_resource_policy("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the policy to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DeleteResourcePolicyErrorBody](amazon_cloud_wan/errors/delete_resource_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_policy(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetResourcePolicyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a resource policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.resource_policy.get_resource_policy("some example string")
    # TODO: Handle 'response' of type GetResourcePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourcePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.resource_policy.get_resource_policy("some example string")
    # TODO: Handle 'response' of type GetResourcePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetResourcePolicyResponse](amazon_cloud_wan/models/get_resource_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetResourcePolicyErrorBody](amazon_cloud_wan/errors/get_resource_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_resource_policy(resource_arn: str, *, body: ResourcePolicyRequest | ResourcePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a resource policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.resource_policy.put_resource_policy("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutResourcePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.resource_policy.put_resource_policy("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource policy. |
| <code>body</code> | <code>[ResourcePolicyRequest](amazon_cloud_wan/models/resource_policy_request.py) \| [ResourcePolicyRequestDict](amazon_cloud_wan/models/resource_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[PutResourcePolicyErrorBody](amazon_cloud_wan/errors/put_resource_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Sites

> Source: [Sites](amazon_cloud_wan/apis/sites.py)

<details>
<summary><code>def create_site(global_network_id: str, *, body: GlobalNetworksSitesRequest | GlobalNetworksSitesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateSiteResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new site in a global network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.sites.create_site("some example string")
    # TODO: Handle 'response' of type CreateSiteResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSiteErrorBody
```

**Async**

```python
try:
    response = await async_client.sites.create_site("some example string")
    # TODO: Handle 'response' of type CreateSiteResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSiteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>body</code> | <code>[GlobalNetworksSitesRequest](amazon_cloud_wan/models/global_networks_sites_request.py) \| [GlobalNetworksSitesRequestDict](amazon_cloud_wan/models/global_networks_sites_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateSiteResponse](amazon_cloud_wan/models/create_site_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[CreateSiteErrorBody](amazon_cloud_wan/errors/create_site_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_site(global_network_id: str, site_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteSiteResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing site. The site cannot be associated with any device or link.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.sites.delete_site("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteSiteResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSiteErrorBody
```

**Async**

```python
try:
    response = await async_client.sites.delete_site("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteSiteResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSiteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>site_id</code> | <code>str</code> | The ID of the site. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteSiteResponse](amazon_cloud_wan/models/delete_site_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DeleteSiteErrorBody](amazon_cloud_wan/errors/delete_site_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sites(global_network_id: str, *, site_ids: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetSitesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about one or more of your sites in a global network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.sites.get_sites("some example string")
    # TODO: Handle 'response' of type GetSitesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSitesErrorBody
```

**Async**

```python
try:
    response = await async_client.sites.get_sites("some example string")
    # TODO: Handle 'response' of type GetSitesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSitesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>site_ids</code> | <code>list&#91;str&#93; \| None</code> | One or more site IDs. The maximum is 10.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetSitesResponse](amazon_cloud_wan/models/get_sites_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetSitesErrorBody](amazon_cloud_wan/errors/get_sites_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_site(global_network_id: str, site_id: str, *, body: GlobalNetworksSitesRequestUpdateSite | GlobalNetworksSitesRequestUpdateSiteDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateSiteResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the information for an existing site. To remove information for any of the parameters, specify an empty string.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.sites.update_site("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateSiteResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSiteErrorBody
```

**Async**

```python
try:
    response = await async_client.sites.update_site("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateSiteResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSiteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>site_id</code> | <code>str</code> | The ID of your site. |
| <code>body</code> | <code>[GlobalNetworksSitesRequestUpdateSite](amazon_cloud_wan/models/global_networks_sites_request_update_site.py) \| [GlobalNetworksSitesRequestUpdateSiteDict](amazon_cloud_wan/models/global_networks_sites_request_update_site.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateSiteResponse](amazon_cloud_wan/models/update_site_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[UpdateSiteErrorBody](amazon_cloud_wan/errors/update_site_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_cloud_wan/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags for a specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_cloud_wan/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_cloud_wan/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tags a specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>body</code> | <code>[TagsRequest](amazon_cloud_wan/models/tags_request.py) \| [TagsRequestDict](amazon_cloud_wan/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_cloud_wan/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from a specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The tag keys to remove from the specified resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_cloud_wan/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TransitGatewayConnectPeerAssociations

> Source: [TransitGatewayConnectPeerAssociations](amazon_cloud_wan/apis/transit_gateway_connect_peer_associations.py)

<details>
<summary><code>def associate_transit_gateway_connect_peer(global_network_id: str, *, body: GlobalNetworksTransitGatewayConnectPeerAssociationsRequest | GlobalNetworksTransitGatewayConnectPeerAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AssociateTransitGatewayConnectPeerResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a transit gateway Connect peer with a device, and optionally, with a link. If you specify a link, it must be associated with the specified device. You can only associate transit gateway Connect peers that have been created on a transit gateway that's registered in your global network. You cannot associate a transit gateway Connect peer with more than one device and link.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.transit_gateway_connect_peer_associations.associate_transit_gateway_connect_peer(
        "some example string"
    )
    # TODO: Handle 'response' of type AssociateTransitGatewayConnectPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateTransitGatewayConnectPeerErrorBody
```

**Async**

```python
try:
    response = await async_client.transit_gateway_connect_peer_associations.associate_transit_gateway_connect_peer(
        "some example string"
    )
    # TODO: Handle 'response' of type AssociateTransitGatewayConnectPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateTransitGatewayConnectPeerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>body</code> | <code>[GlobalNetworksTransitGatewayConnectPeerAssociationsRequest](amazon_cloud_wan/models/global_networks_transit_gateway_connect_peer_associations_request.py) \| [GlobalNetworksTransitGatewayConnectPeerAssociationsRequestDict](amazon_cloud_wan/models/global_networks_transit_gateway_connect_peer_associations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AssociateTransitGatewayConnectPeerResponse](amazon_cloud_wan/models/associate_transit_gateway_connect_peer_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[AssociateTransitGatewayConnectPeerErrorBody](amazon_cloud_wan/errors/associate_transit_gateway_connect_peer_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_cloud_wan/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_transit_gateway_connect_peer(global_network_id: str, transit_gateway_connect_peer_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> DisassociateTransitGatewayConnectPeerResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a transit gateway Connect peer from a device and link.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.transit_gateway_connect_peer_associations.disassociate_transit_gateway_connect_peer(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DisassociateTransitGatewayConnectPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateTransitGatewayConnectPeerErrorBody
```

**Async**

```python
try:
    response = await async_client.transit_gateway_connect_peer_associations.disassociate_transit_gateway_connect_peer(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DisassociateTransitGatewayConnectPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateTransitGatewayConnectPeerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>transit_gateway_connect_peer_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the transit gateway Connect peer. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DisassociateTransitGatewayConnectPeerResponse](amazon_cloud_wan/models/disassociate_transit_gateway_connect_peer_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DisassociateTransitGatewayConnectPeerErrorBody](amazon_cloud_wan/errors/disassociate_transit_gateway_connect_peer_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_transit_gateway_connect_peer_associations(global_network_id: str, *, transit_gateway_connect_peer_arns: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetTransitGatewayConnectPeerAssociationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about one or more of your transit gateway Connect peer associations in a global network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.transit_gateway_connect_peer_associations.get_transit_gateway_connect_peer_associations(
        "some example string"
    )
    # TODO: Handle 'response' of type GetTransitGatewayConnectPeerAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTransitGatewayConnectPeerAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.transit_gateway_connect_peer_associations.get_transit_gateway_connect_peer_associations(
        "some example string"
    )
    # TODO: Handle 'response' of type GetTransitGatewayConnectPeerAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTransitGatewayConnectPeerAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>transit_gateway_connect_peer_arns</code> | <code>list&#91;str&#93; \| None</code> | One or more transit gateway Connect peer Amazon Resource Names (ARNs).<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetTransitGatewayConnectPeerAssociationsResponse](amazon_cloud_wan/models/get_transit_gateway_connect_peer_associations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetTransitGatewayConnectPeerAssociationsErrorBody](amazon_cloud_wan/errors/get_transit_gateway_connect_peer_associations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TransitGatewayRegistrations

> Source: [TransitGatewayRegistrations](amazon_cloud_wan/apis/transit_gateway_registrations.py)

<details>
<summary><code>def deregister_transit_gateway(global_network_id: str, transit_gateway_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> DeregisterTransitGatewayResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deregisters a transit gateway from your global network. This action does not delete your transit gateway, or modify any of its attachments. This action removes any customer gateway associations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.transit_gateway_registrations.deregister_transit_gateway(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DeregisterTransitGatewayResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterTransitGatewayErrorBody
```

**Async**

```python
try:
    response = await async_client.transit_gateway_registrations.deregister_transit_gateway(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type DeregisterTransitGatewayResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterTransitGatewayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>transit_gateway_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the transit gateway. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeregisterTransitGatewayResponse](amazon_cloud_wan/models/deregister_transit_gateway_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[DeregisterTransitGatewayErrorBody](amazon_cloud_wan/errors/deregister_transit_gateway_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_transit_gateway_registrations(global_network_id: str, *, transit_gateway_arns: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetTransitGatewayRegistrationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the transit gateway registrations in a specified global network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.transit_gateway_registrations.get_transit_gateway_registrations("some example string")
    # TODO: Handle 'response' of type GetTransitGatewayRegistrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTransitGatewayRegistrationsErrorBody
```

**Async**

```python
try:
    response = await async_client.transit_gateway_registrations.get_transit_gateway_registrations("some example string")
    # TODO: Handle 'response' of type GetTransitGatewayRegistrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTransitGatewayRegistrationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>transit_gateway_arns</code> | <code>list&#91;str&#93; \| None</code> | The Amazon Resource Names (ARNs) of one or more transit gateways. The maximum is 10.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetTransitGatewayRegistrationsResponse](amazon_cloud_wan/models/get_transit_gateway_registrations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetTransitGatewayRegistrationsErrorBody](amazon_cloud_wan/errors/get_transit_gateway_registrations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_transit_gateway(global_network_id: str, *, body: GlobalNetworksTransitGatewayRegistrationsRequest | GlobalNetworksTransitGatewayRegistrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RegisterTransitGatewayResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers a transit gateway in your global network. Not all Regions support transit gateways for global networks. For a list of the supported Regions, see Region Availability in the Amazon Web Services Transit Gateways for Global Networks User Guide. The transit gateway can be in any of the supported Amazon Web Services Regions, but it must be owned by the same Amazon Web Services account that owns the global network. You cannot register a transit gateway in more than one global network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.transit_gateway_registrations.register_transit_gateway("some example string")
    # TODO: Handle 'response' of type RegisterTransitGatewayResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterTransitGatewayErrorBody
```

**Async**

```python
try:
    response = await async_client.transit_gateway_registrations.register_transit_gateway("some example string")
    # TODO: Handle 'response' of type RegisterTransitGatewayResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterTransitGatewayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>global_network_id</code> | <code>str</code> | The ID of the global network. |
| <code>body</code> | <code>[GlobalNetworksTransitGatewayRegistrationsRequest](amazon_cloud_wan/models/global_networks_transit_gateway_registrations_request.py) \| [GlobalNetworksTransitGatewayRegistrationsRequestDict](amazon_cloud_wan/models/global_networks_transit_gateway_registrations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RegisterTransitGatewayResponse](amazon_cloud_wan/models/register_transit_gateway_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[RegisterTransitGatewayErrorBody](amazon_cloud_wan/errors/register_transit_gateway_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## VpcAttachments

> Source: [VpcAttachments](amazon_cloud_wan/apis/vpc_attachments.py)

<details>
<summary><code>def create_vpc_attachment(*, body: VpcAttachmentsRequest | VpcAttachmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateVpcAttachmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a VPC attachment on an edge location of a core network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.vpc_attachments.create_vpc_attachment()
    # TODO: Handle 'response' of type CreateVpcAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateVpcAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.vpc_attachments.create_vpc_attachment()
    # TODO: Handle 'response' of type CreateVpcAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateVpcAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[VpcAttachmentsRequest](amazon_cloud_wan/models/vpc_attachments_request.py) \| [VpcAttachmentsRequestDict](amazon_cloud_wan/models/vpc_attachments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateVpcAttachmentResponse](amazon_cloud_wan/models/create_vpc_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[CreateVpcAttachmentErrorBody](amazon_cloud_wan/errors/create_vpc_attachment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_vpc_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetVpcAttachmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a VPC attachment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.vpc_attachments.get_vpc_attachment("some example string")
    # TODO: Handle 'response' of type GetVpcAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetVpcAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.vpc_attachments.get_vpc_attachment("some example string")
    # TODO: Handle 'response' of type GetVpcAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetVpcAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attachment_id</code> | <code>str</code> | The ID of the attachment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetVpcAttachmentResponse](amazon_cloud_wan/models/get_vpc_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[GetVpcAttachmentErrorBody](amazon_cloud_wan/errors/get_vpc_attachment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_vpc_attachment(attachment_id: str, *, body: VpcAttachmentsRequestUpdateVpcAttachment | VpcAttachmentsRequestUpdateVpcAttachmentDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateVpcAttachmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a VPC attachment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.vpc_attachments.update_vpc_attachment("some example string")
    # TODO: Handle 'response' of type UpdateVpcAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateVpcAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.vpc_attachments.update_vpc_attachment("some example string")
    # TODO: Handle 'response' of type UpdateVpcAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateVpcAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attachment_id</code> | <code>str</code> | The ID of the attachment. |
| <code>body</code> | <code>[VpcAttachmentsRequestUpdateVpcAttachment](amazon_cloud_wan/models/vpc_attachments_request_update_vpc_attachment.py) \| [VpcAttachmentsRequestUpdateVpcAttachmentDict](amazon_cloud_wan/models/vpc_attachments_request_update_vpc_attachment.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_wan/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateVpcAttachmentResponse](amazon_cloud_wan/models/update_vpc_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_cloud_wan/core/exceptions.py)&#91;[UpdateVpcAttachmentErrorBody](amazon_cloud_wan/errors/update_vpc_attachment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloud_wan/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloud_wan/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_cloud_wan/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloud_wan/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloud_wan/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloud_wan/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_wan/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

