# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonCloudWanClient](amazon_cloud_wan/client.py)

## ConnectPeerAssociations

> Source: [ConnectPeerAssociations](amazon_cloud_wan/apis/connect_peer_associations.py)

<details>
<summary><code>def associate_connect_peer(global_network_id: str, *, body: GlobalNetworksConnectPeerAssociationsRequest | GlobalNetworksConnectPeerAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociateConnectPeerResponse, AssociateConnectPeerErrorBody]</code></summary>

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
result = client.connect_peer_associations.with_raw_response.associate_connect_peer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateConnectPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateConnectPeerErrorBody
```

**Async**

```python
result = await async_client.connect_peer_associations.with_raw_response.associate_connect_peer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateConnectPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateConnectPeerErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[AssociateConnectPeerResponse](amazon_cloud_wan/models/associate_connect_peer_response.py), [AssociateConnectPeerErrorBody](amazon_cloud_wan/errors/associate_connect_peer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociateConnectPeerResponse](amazon_cloud_wan/models/associate_connect_peer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociateConnectPeerErrorBody](amazon_cloud_wan/errors/associate_connect_peer_error.py)</code>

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
<summary><code>def disassociate_connect_peer(global_network_id: str, connect_peer_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociateConnectPeerResponse, DisassociateConnectPeerErrorBody]</code></summary>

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
result = client.connect_peer_associations.with_raw_response.disassociate_connect_peer(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateConnectPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateConnectPeerErrorBody
```

**Async**

```python
result = await async_client.connect_peer_associations.with_raw_response.disassociate_connect_peer(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateConnectPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateConnectPeerErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DisassociateConnectPeerResponse](amazon_cloud_wan/models/disassociate_connect_peer_response.py), [DisassociateConnectPeerErrorBody](amazon_cloud_wan/errors/disassociate_connect_peer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociateConnectPeerResponse](amazon_cloud_wan/models/disassociate_connect_peer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateConnectPeerErrorBody](amazon_cloud_wan/errors/disassociate_connect_peer_error.py)</code>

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
<summary><code>def get_connect_peer_associations(global_network_id: str, *, connect_peer_ids: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConnectPeerAssociationsResponse, GetConnectPeerAssociationsErrorBody]</code></summary>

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
result = client.connect_peer_associations.with_raw_response.get_connect_peer_associations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectPeerAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectPeerAssociationsErrorBody
```

**Async**

```python
result = await async_client.connect_peer_associations.with_raw_response.get_connect_peer_associations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectPeerAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectPeerAssociationsErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetConnectPeerAssociationsResponse](amazon_cloud_wan/models/get_connect_peer_associations_response.py), [GetConnectPeerAssociationsErrorBody](amazon_cloud_wan/errors/get_connect_peer_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConnectPeerAssociationsResponse](amazon_cloud_wan/models/get_connect_peer_associations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConnectPeerAssociationsErrorBody](amazon_cloud_wan/errors/get_connect_peer_associations_error.py)</code>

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
<summary><code>def create_connect_peer(*, body: ConnectPeersRequest | ConnectPeersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateConnectPeerResponse, CreateConnectPeerErrorBody]</code></summary>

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
result = client.connect_peers.with_raw_response.create_connect_peer()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectPeerErrorBody
```

**Async**

```python
result = await async_client.connect_peers.with_raw_response.create_connect_peer()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectPeerErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[CreateConnectPeerResponse](amazon_cloud_wan/models/create_connect_peer_response.py), [CreateConnectPeerErrorBody](amazon_cloud_wan/errors/create_connect_peer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateConnectPeerResponse](amazon_cloud_wan/models/create_connect_peer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateConnectPeerErrorBody](amazon_cloud_wan/errors/create_connect_peer_error.py)</code>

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
<summary><code>def delete_connect_peer(connect_peer_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteConnectPeerResponse, DeleteConnectPeerErrorBody]</code></summary>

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
result = client.connect_peers.with_raw_response.delete_connect_peer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteConnectPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectPeerErrorBody
```

**Async**

```python
result = await async_client.connect_peers.with_raw_response.delete_connect_peer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteConnectPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectPeerErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DeleteConnectPeerResponse](amazon_cloud_wan/models/delete_connect_peer_response.py), [DeleteConnectPeerErrorBody](amazon_cloud_wan/errors/delete_connect_peer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteConnectPeerResponse](amazon_cloud_wan/models/delete_connect_peer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteConnectPeerErrorBody](amazon_cloud_wan/errors/delete_connect_peer_error.py)</code>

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
<summary><code>def get_connect_peer(connect_peer_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConnectPeerResponse, GetConnectPeerErrorBody]</code></summary>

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
result = client.connect_peers.with_raw_response.get_connect_peer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectPeerErrorBody
```

**Async**

```python
result = await async_client.connect_peers.with_raw_response.get_connect_peer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectPeerErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetConnectPeerResponse](amazon_cloud_wan/models/get_connect_peer_response.py), [GetConnectPeerErrorBody](amazon_cloud_wan/errors/get_connect_peer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConnectPeerResponse](amazon_cloud_wan/models/get_connect_peer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConnectPeerErrorBody](amazon_cloud_wan/errors/get_connect_peer_error.py)</code>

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
<summary><code>def list_connect_peers(*, core_network_id: str | None = None, connect_attachment_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListConnectPeersResponse, ListConnectPeersErrorBody]</code></summary>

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
result = client.connect_peers.with_raw_response.list_connect_peers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectPeersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectPeersErrorBody
```

**Async**

```python
result = await async_client.connect_peers.with_raw_response.list_connect_peers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectPeersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectPeersErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[ListConnectPeersResponse](amazon_cloud_wan/models/list_connect_peers_response.py), [ListConnectPeersErrorBody](amazon_cloud_wan/errors/list_connect_peers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListConnectPeersResponse](amazon_cloud_wan/models/list_connect_peers_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListConnectPeersErrorBody](amazon_cloud_wan/errors/list_connect_peers_error.py)</code>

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
<summary><code>def create_connection(global_network_id: str, *, body: GlobalNetworksConnectionsRequest | GlobalNetworksConnectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateConnectionResponse, CreateConnectionErrorBody]</code></summary>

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
result = client.connections.with_raw_response.create_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectionErrorBody
```

**Async**

```python
result = await async_client.connections.with_raw_response.create_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectionErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[CreateConnectionResponse](amazon_cloud_wan/models/create_connection_response.py), [CreateConnectionErrorBody](amazon_cloud_wan/errors/create_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateConnectionResponse](amazon_cloud_wan/models/create_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateConnectionErrorBody](amazon_cloud_wan/errors/create_connection_error.py)</code>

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
<summary><code>def delete_connection(global_network_id: str, connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteConnectionResponse, DeleteConnectionErrorBody]</code></summary>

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
result = client.connections.with_raw_response.delete_connection("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectionErrorBody
```

**Async**

```python
result = await async_client.connections.with_raw_response.delete_connection(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectionErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DeleteConnectionResponse](amazon_cloud_wan/models/delete_connection_response.py), [DeleteConnectionErrorBody](amazon_cloud_wan/errors/delete_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteConnectionResponse](amazon_cloud_wan/models/delete_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteConnectionErrorBody](amazon_cloud_wan/errors/delete_connection_error.py)</code>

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
<summary><code>def get_connections(global_network_id: str, *, connection_ids: list[str] | None = None, device_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConnectionsResponse, GetConnectionsErrorBody]</code></summary>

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
result = client.connections.with_raw_response.get_connections("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectionsErrorBody
```

**Async**

```python
result = await async_client.connections.with_raw_response.get_connections("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectionsErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetConnectionsResponse](amazon_cloud_wan/models/get_connections_response.py), [GetConnectionsErrorBody](amazon_cloud_wan/errors/get_connections_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConnectionsResponse](amazon_cloud_wan/models/get_connections_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConnectionsErrorBody](amazon_cloud_wan/errors/get_connections_error.py)</code>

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
<summary><code>def update_connection(global_network_id: str, connection_id: str, *, body: GlobalNetworksConnectionsRequestUpdateConnection | GlobalNetworksConnectionsRequestUpdateConnectionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateConnectionResponse, UpdateConnectionErrorBody]</code></summary>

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
result = client.connections.with_raw_response.update_connection("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectionErrorBody
```

**Async**

```python
result = await async_client.connections.with_raw_response.update_connection(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectionErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[UpdateConnectionResponse](amazon_cloud_wan/models/update_connection_response.py), [UpdateConnectionErrorBody](amazon_cloud_wan/errors/update_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateConnectionResponse](amazon_cloud_wan/models/update_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateConnectionErrorBody](amazon_cloud_wan/errors/update_connection_error.py)</code>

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
<summary><code>def create_core_network(*, body: CoreNetworksRequest | CoreNetworksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateCoreNetworkResponse, CreateCoreNetworkErrorBody]</code></summary>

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
result = client.core_networks.with_raw_response.create_core_network()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCoreNetworkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCoreNetworkErrorBody
```

**Async**

```python
result = await async_client.core_networks.with_raw_response.create_core_network()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCoreNetworkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCoreNetworkErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[CreateCoreNetworkResponse](amazon_cloud_wan/models/create_core_network_response.py), [CreateCoreNetworkErrorBody](amazon_cloud_wan/errors/create_core_network_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateCoreNetworkResponse](amazon_cloud_wan/models/create_core_network_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateCoreNetworkErrorBody](amazon_cloud_wan/errors/create_core_network_error.py)</code>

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
<summary><code>def delete_core_network(core_network_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteCoreNetworkResponse, DeleteCoreNetworkErrorBody]</code></summary>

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
result = client.core_networks.with_raw_response.delete_core_network("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteCoreNetworkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCoreNetworkErrorBody
```

**Async**

```python
result = await async_client.core_networks.with_raw_response.delete_core_network("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteCoreNetworkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCoreNetworkErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DeleteCoreNetworkResponse](amazon_cloud_wan/models/delete_core_network_response.py), [DeleteCoreNetworkErrorBody](amazon_cloud_wan/errors/delete_core_network_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteCoreNetworkResponse](amazon_cloud_wan/models/delete_core_network_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCoreNetworkErrorBody](amazon_cloud_wan/errors/delete_core_network_error.py)</code>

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
<summary><code>def delete_core_network_prefix_list_association(core_network_id: str, prefix_list_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteCoreNetworkPrefixListAssociationResponse, DeleteCoreNetworkPrefixListAssociationErrorBody]</code></summary>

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
result = client.core_networks.with_raw_response.delete_core_network_prefix_list_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteCoreNetworkPrefixListAssociationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCoreNetworkPrefixListAssociationErrorBody
```

**Async**

```python
result = await async_client.core_networks.with_raw_response.delete_core_network_prefix_list_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteCoreNetworkPrefixListAssociationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCoreNetworkPrefixListAssociationErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DeleteCoreNetworkPrefixListAssociationResponse](amazon_cloud_wan/models/delete_core_network_prefix_list_association_response.py), [DeleteCoreNetworkPrefixListAssociationErrorBody](amazon_cloud_wan/errors/delete_core_network_prefix_list_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteCoreNetworkPrefixListAssociationResponse](amazon_cloud_wan/models/delete_core_network_prefix_list_association_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCoreNetworkPrefixListAssociationErrorBody](amazon_cloud_wan/errors/delete_core_network_prefix_list_association_error.py)</code>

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
<summary><code>def get_core_network(core_network_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCoreNetworkResponse, GetCoreNetworkErrorBody]</code></summary>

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
result = client.core_networks.with_raw_response.get_core_network("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoreNetworkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoreNetworkErrorBody
```

**Async**

```python
result = await async_client.core_networks.with_raw_response.get_core_network("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoreNetworkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoreNetworkErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetCoreNetworkResponse](amazon_cloud_wan/models/get_core_network_response.py), [GetCoreNetworkErrorBody](amazon_cloud_wan/errors/get_core_network_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCoreNetworkResponse](amazon_cloud_wan/models/get_core_network_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCoreNetworkErrorBody](amazon_cloud_wan/errors/get_core_network_error.py)</code>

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
<summary><code>def list_core_networks(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCoreNetworksResponse, ListCoreNetworksErrorBody]</code></summary>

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
result = client.core_networks.with_raw_response.list_core_networks()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoreNetworksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoreNetworksErrorBody
```

**Async**

```python
result = await async_client.core_networks.with_raw_response.list_core_networks()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoreNetworksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoreNetworksErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[ListCoreNetworksResponse](amazon_cloud_wan/models/list_core_networks_response.py), [ListCoreNetworksErrorBody](amazon_cloud_wan/errors/list_core_networks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCoreNetworksResponse](amazon_cloud_wan/models/list_core_networks_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCoreNetworksErrorBody](amazon_cloud_wan/errors/list_core_networks_error.py)</code>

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
<summary><code>def update_core_network(core_network_id: str, *, body: CoreNetworksRequestUpdateCoreNetwork | CoreNetworksRequestUpdateCoreNetworkDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateCoreNetworkResponse, UpdateCoreNetworkErrorBody]</code></summary>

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
result = client.core_networks.with_raw_response.update_core_network("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCoreNetworkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCoreNetworkErrorBody
```

**Async**

```python
result = await async_client.core_networks.with_raw_response.update_core_network("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCoreNetworkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCoreNetworkErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[UpdateCoreNetworkResponse](amazon_cloud_wan/models/update_core_network_response.py), [UpdateCoreNetworkErrorBody](amazon_cloud_wan/errors/update_core_network_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateCoreNetworkResponse](amazon_cloud_wan/models/update_core_network_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateCoreNetworkErrorBody](amazon_cloud_wan/errors/update_core_network_error.py)</code>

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
<summary><code>def associate_customer_gateway(global_network_id: str, *, body: GlobalNetworksCustomerGatewayAssociationsRequest | GlobalNetworksCustomerGatewayAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociateCustomerGatewayResponse, AssociateCustomerGatewayErrorBody]</code></summary>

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
result = client.customer_gateway_associations.with_raw_response.associate_customer_gateway("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateCustomerGatewayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateCustomerGatewayErrorBody
```

**Async**

```python
result = await async_client.customer_gateway_associations.with_raw_response.associate_customer_gateway(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateCustomerGatewayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateCustomerGatewayErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[AssociateCustomerGatewayResponse](amazon_cloud_wan/models/associate_customer_gateway_response.py), [AssociateCustomerGatewayErrorBody](amazon_cloud_wan/errors/associate_customer_gateway_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociateCustomerGatewayResponse](amazon_cloud_wan/models/associate_customer_gateway_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociateCustomerGatewayErrorBody](amazon_cloud_wan/errors/associate_customer_gateway_error.py)</code>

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
<summary><code>def disassociate_customer_gateway(global_network_id: str, customer_gateway_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociateCustomerGatewayResponse, DisassociateCustomerGatewayErrorBody]</code></summary>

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
result = client.customer_gateway_associations.with_raw_response.disassociate_customer_gateway(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateCustomerGatewayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateCustomerGatewayErrorBody
```

**Async**

```python
result = await async_client.customer_gateway_associations.with_raw_response.disassociate_customer_gateway(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateCustomerGatewayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateCustomerGatewayErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DisassociateCustomerGatewayResponse](amazon_cloud_wan/models/disassociate_customer_gateway_response.py), [DisassociateCustomerGatewayErrorBody](amazon_cloud_wan/errors/disassociate_customer_gateway_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociateCustomerGatewayResponse](amazon_cloud_wan/models/disassociate_customer_gateway_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateCustomerGatewayErrorBody](amazon_cloud_wan/errors/disassociate_customer_gateway_error.py)</code>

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
<summary><code>def get_customer_gateway_associations(global_network_id: str, *, customer_gateway_arns: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCustomerGatewayAssociationsResponse, GetCustomerGatewayAssociationsErrorBody]</code></summary>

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
result = client.customer_gateway_associations.with_raw_response.get_customer_gateway_associations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCustomerGatewayAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCustomerGatewayAssociationsErrorBody
```

**Async**

```python
result = await async_client.customer_gateway_associations.with_raw_response.get_customer_gateway_associations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCustomerGatewayAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCustomerGatewayAssociationsErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetCustomerGatewayAssociationsResponse](amazon_cloud_wan/models/get_customer_gateway_associations_response.py), [GetCustomerGatewayAssociationsErrorBody](amazon_cloud_wan/errors/get_customer_gateway_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCustomerGatewayAssociationsResponse](amazon_cloud_wan/models/get_customer_gateway_associations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCustomerGatewayAssociationsErrorBody](amazon_cloud_wan/errors/get_customer_gateway_associations_error.py)</code>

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
<summary><code>def create_device(global_network_id: str, *, body: GlobalNetworksDevicesRequest | GlobalNetworksDevicesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDeviceResponse, CreateDeviceErrorBody]</code></summary>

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
result = client.devices.with_raw_response.create_device("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeviceErrorBody
```

**Async**

```python
result = await async_client.devices.with_raw_response.create_device("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeviceErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[CreateDeviceResponse](amazon_cloud_wan/models/create_device_response.py), [CreateDeviceErrorBody](amazon_cloud_wan/errors/create_device_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDeviceResponse](amazon_cloud_wan/models/create_device_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDeviceErrorBody](amazon_cloud_wan/errors/create_device_error.py)</code>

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
<summary><code>def delete_device(global_network_id: str, device_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDeviceResponse, DeleteDeviceErrorBody]</code></summary>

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
result = client.devices.with_raw_response.delete_device("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeviceErrorBody
```

**Async**

```python
result = await async_client.devices.with_raw_response.delete_device("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeviceErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DeleteDeviceResponse](amazon_cloud_wan/models/delete_device_response.py), [DeleteDeviceErrorBody](amazon_cloud_wan/errors/delete_device_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDeviceResponse](amazon_cloud_wan/models/delete_device_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDeviceErrorBody](amazon_cloud_wan/errors/delete_device_error.py)</code>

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
<summary><code>def get_devices(global_network_id: str, *, device_ids: list[str] | None = None, site_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDevicesResponse, GetDevicesErrorBody]</code></summary>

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
result = client.devices.with_raw_response.get_devices("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDevicesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDevicesErrorBody
```

**Async**

```python
result = await async_client.devices.with_raw_response.get_devices("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDevicesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDevicesErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetDevicesResponse](amazon_cloud_wan/models/get_devices_response.py), [GetDevicesErrorBody](amazon_cloud_wan/errors/get_devices_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDevicesResponse](amazon_cloud_wan/models/get_devices_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDevicesErrorBody](amazon_cloud_wan/errors/get_devices_error.py)</code>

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
<summary><code>def update_device(global_network_id: str, device_id: str, *, body: GlobalNetworksDevicesRequestUpdateDevice | GlobalNetworksDevicesRequestUpdateDeviceDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDeviceResponse, UpdateDeviceErrorBody]</code></summary>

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
result = client.devices.with_raw_response.update_device("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDeviceErrorBody
```

**Async**

```python
result = await async_client.devices.with_raw_response.update_device("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDeviceErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[UpdateDeviceResponse](amazon_cloud_wan/models/update_device_response.py), [UpdateDeviceErrorBody](amazon_cloud_wan/errors/update_device_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDeviceResponse](amazon_cloud_wan/models/update_device_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDeviceErrorBody](amazon_cloud_wan/errors/update_device_error.py)</code>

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
<summary><code>def create_direct_connect_gateway_attachment(*, body: DirectConnectGatewayAttachmentsRequest | DirectConnectGatewayAttachmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDirectConnectGatewayAttachmentResponse, CreateDirectConnectGatewayAttachmentErrorBody]</code></summary>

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
result = client.direct_connect_gateway_attachments.with_raw_response.create_direct_connect_gateway_attachment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDirectConnectGatewayAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDirectConnectGatewayAttachmentErrorBody
```

**Async**

```python
result = await async_client.direct_connect_gateway_attachments.with_raw_response.create_direct_connect_gateway_attachment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDirectConnectGatewayAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDirectConnectGatewayAttachmentErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[CreateDirectConnectGatewayAttachmentResponse](amazon_cloud_wan/models/create_direct_connect_gateway_attachment_response.py), [CreateDirectConnectGatewayAttachmentErrorBody](amazon_cloud_wan/errors/create_direct_connect_gateway_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDirectConnectGatewayAttachmentResponse](amazon_cloud_wan/models/create_direct_connect_gateway_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDirectConnectGatewayAttachmentErrorBody](amazon_cloud_wan/errors/create_direct_connect_gateway_attachment_error.py)</code>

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
<summary><code>def get_direct_connect_gateway_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDirectConnectGatewayAttachmentResponse, GetDirectConnectGatewayAttachmentErrorBody]</code></summary>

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
result = client.direct_connect_gateway_attachments.with_raw_response.get_direct_connect_gateway_attachment(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDirectConnectGatewayAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDirectConnectGatewayAttachmentErrorBody
```

**Async**

```python
result = await async_client.direct_connect_gateway_attachments.with_raw_response.get_direct_connect_gateway_attachment(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDirectConnectGatewayAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDirectConnectGatewayAttachmentErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetDirectConnectGatewayAttachmentResponse](amazon_cloud_wan/models/get_direct_connect_gateway_attachment_response.py), [GetDirectConnectGatewayAttachmentErrorBody](amazon_cloud_wan/errors/get_direct_connect_gateway_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDirectConnectGatewayAttachmentResponse](amazon_cloud_wan/models/get_direct_connect_gateway_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDirectConnectGatewayAttachmentErrorBody](amazon_cloud_wan/errors/get_direct_connect_gateway_attachment_error.py)</code>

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
<summary><code>def update_direct_connect_gateway_attachment(attachment_id: str, *, body: DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachment | DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachmentDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDirectConnectGatewayAttachmentResponse, UpdateDirectConnectGatewayAttachmentErrorBody]</code></summary>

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
result = client.direct_connect_gateway_attachments.with_raw_response.update_direct_connect_gateway_attachment(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDirectConnectGatewayAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDirectConnectGatewayAttachmentErrorBody
```

**Async**

```python
result = await async_client.direct_connect_gateway_attachments.with_raw_response.update_direct_connect_gateway_attachment(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDirectConnectGatewayAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDirectConnectGatewayAttachmentErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[UpdateDirectConnectGatewayAttachmentResponse](amazon_cloud_wan/models/update_direct_connect_gateway_attachment_response.py), [UpdateDirectConnectGatewayAttachmentErrorBody](amazon_cloud_wan/errors/update_direct_connect_gateway_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDirectConnectGatewayAttachmentResponse](amazon_cloud_wan/models/update_direct_connect_gateway_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDirectConnectGatewayAttachmentErrorBody](amazon_cloud_wan/errors/update_direct_connect_gateway_attachment_error.py)</code>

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
<summary><code>def create_global_network(*, body: GlobalNetworksRequest | GlobalNetworksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateGlobalNetworkResponse, CreateGlobalNetworkErrorBody]</code></summary>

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
result = client.global_networks.with_raw_response.create_global_network()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGlobalNetworkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGlobalNetworkErrorBody
```

**Async**

```python
result = await async_client.global_networks.with_raw_response.create_global_network()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGlobalNetworkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGlobalNetworkErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[CreateGlobalNetworkResponse](amazon_cloud_wan/models/create_global_network_response.py), [CreateGlobalNetworkErrorBody](amazon_cloud_wan/errors/create_global_network_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateGlobalNetworkResponse](amazon_cloud_wan/models/create_global_network_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateGlobalNetworkErrorBody](amazon_cloud_wan/errors/create_global_network_error.py)</code>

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
<summary><code>def delete_global_network(global_network_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteGlobalNetworkResponse, DeleteGlobalNetworkErrorBody]</code></summary>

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
result = client.global_networks.with_raw_response.delete_global_network("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteGlobalNetworkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGlobalNetworkErrorBody
```

**Async**

```python
result = await async_client.global_networks.with_raw_response.delete_global_network("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteGlobalNetworkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGlobalNetworkErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DeleteGlobalNetworkResponse](amazon_cloud_wan/models/delete_global_network_response.py), [DeleteGlobalNetworkErrorBody](amazon_cloud_wan/errors/delete_global_network_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteGlobalNetworkResponse](amazon_cloud_wan/models/delete_global_network_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteGlobalNetworkErrorBody](amazon_cloud_wan/errors/delete_global_network_error.py)</code>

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
<summary><code>def describe_global_networks(*, global_network_ids: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeGlobalNetworksResponse, DescribeGlobalNetworksErrorBody]</code></summary>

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
result = client.global_networks.with_raw_response.describe_global_networks()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeGlobalNetworksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGlobalNetworksErrorBody
```

**Async**

```python
result = await async_client.global_networks.with_raw_response.describe_global_networks()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeGlobalNetworksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGlobalNetworksErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DescribeGlobalNetworksResponse](amazon_cloud_wan/models/describe_global_networks_response.py), [DescribeGlobalNetworksErrorBody](amazon_cloud_wan/errors/describe_global_networks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeGlobalNetworksResponse](amazon_cloud_wan/models/describe_global_networks_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeGlobalNetworksErrorBody](amazon_cloud_wan/errors/describe_global_networks_error.py)</code>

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
<summary><code>def update_global_network(global_network_id: str, *, body: GlobalNetworksRequestUpdateGlobalNetwork | GlobalNetworksRequestUpdateGlobalNetworkDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateGlobalNetworkResponse, UpdateGlobalNetworkErrorBody]</code></summary>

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
result = client.global_networks.with_raw_response.update_global_network("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateGlobalNetworkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGlobalNetworkErrorBody
```

**Async**

```python
result = await async_client.global_networks.with_raw_response.update_global_network("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateGlobalNetworkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGlobalNetworkErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[UpdateGlobalNetworkResponse](amazon_cloud_wan/models/update_global_network_response.py), [UpdateGlobalNetworkErrorBody](amazon_cloud_wan/errors/update_global_network_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateGlobalNetworkResponse](amazon_cloud_wan/models/update_global_network_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateGlobalNetworkErrorBody](amazon_cloud_wan/errors/update_global_network_error.py)</code>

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
<summary><code>def associate_link(global_network_id: str, *, body: GlobalNetworksLinkAssociationsRequest | GlobalNetworksLinkAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociateLinkResponse, AssociateLinkErrorBody]</code></summary>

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
result = client.link_associations.with_raw_response.associate_link("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateLinkErrorBody
```

**Async**

```python
result = await async_client.link_associations.with_raw_response.associate_link("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateLinkErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[AssociateLinkResponse](amazon_cloud_wan/models/associate_link_response.py), [AssociateLinkErrorBody](amazon_cloud_wan/errors/associate_link_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociateLinkResponse](amazon_cloud_wan/models/associate_link_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociateLinkErrorBody](amazon_cloud_wan/errors/associate_link_error.py)</code>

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
<summary><code>def disassociate_link(global_network_id: str, device_id: str, link_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociateLinkResponse, DisassociateLinkErrorBody]</code></summary>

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
result = client.link_associations.with_raw_response.disassociate_link(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateLinkErrorBody
```

**Async**

```python
result = await async_client.link_associations.with_raw_response.disassociate_link(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateLinkErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DisassociateLinkResponse](amazon_cloud_wan/models/disassociate_link_response.py), [DisassociateLinkErrorBody](amazon_cloud_wan/errors/disassociate_link_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociateLinkResponse](amazon_cloud_wan/models/disassociate_link_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateLinkErrorBody](amazon_cloud_wan/errors/disassociate_link_error.py)</code>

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
<summary><code>def get_link_associations(global_network_id: str, *, device_id: str | None = None, link_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetLinkAssociationsResponse, GetLinkAssociationsErrorBody]</code></summary>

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
result = client.link_associations.with_raw_response.get_link_associations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLinkAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLinkAssociationsErrorBody
```

**Async**

```python
result = await async_client.link_associations.with_raw_response.get_link_associations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLinkAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLinkAssociationsErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetLinkAssociationsResponse](amazon_cloud_wan/models/get_link_associations_response.py), [GetLinkAssociationsErrorBody](amazon_cloud_wan/errors/get_link_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetLinkAssociationsResponse](amazon_cloud_wan/models/get_link_associations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetLinkAssociationsErrorBody](amazon_cloud_wan/errors/get_link_associations_error.py)</code>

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
<summary><code>def create_link(global_network_id: str, *, body: GlobalNetworksLinksRequest | GlobalNetworksLinksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateLinkResponse, CreateLinkErrorBody]</code></summary>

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
result = client.links.with_raw_response.create_link("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLinkErrorBody
```

**Async**

```python
result = await async_client.links.with_raw_response.create_link("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLinkErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[CreateLinkResponse](amazon_cloud_wan/models/create_link_response.py), [CreateLinkErrorBody](amazon_cloud_wan/errors/create_link_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateLinkResponse](amazon_cloud_wan/models/create_link_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateLinkErrorBody](amazon_cloud_wan/errors/create_link_error.py)</code>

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
<summary><code>def delete_link(global_network_id: str, link_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteLinkResponse, DeleteLinkErrorBody]</code></summary>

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
result = client.links.with_raw_response.delete_link("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLinkErrorBody
```

**Async**

```python
result = await async_client.links.with_raw_response.delete_link("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLinkErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DeleteLinkResponse](amazon_cloud_wan/models/delete_link_response.py), [DeleteLinkErrorBody](amazon_cloud_wan/errors/delete_link_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteLinkResponse](amazon_cloud_wan/models/delete_link_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteLinkErrorBody](amazon_cloud_wan/errors/delete_link_error.py)</code>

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
<summary><code>def get_links(global_network_id: str, *, link_ids: list[str] | None = None, site_id: str | None = None, type_: str | None = None, provider: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetLinksResponse, GetLinksErrorBody]</code></summary>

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
result = client.links.with_raw_response.get_links("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLinksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLinksErrorBody
```

**Async**

```python
result = await async_client.links.with_raw_response.get_links("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLinksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLinksErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetLinksResponse](amazon_cloud_wan/models/get_links_response.py), [GetLinksErrorBody](amazon_cloud_wan/errors/get_links_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetLinksResponse](amazon_cloud_wan/models/get_links_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetLinksErrorBody](amazon_cloud_wan/errors/get_links_error.py)</code>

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
<summary><code>def update_link(global_network_id: str, link_id: str, *, body: GlobalNetworksLinksRequestUpdateLink | GlobalNetworksLinksRequestUpdateLinkDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateLinkResponse, UpdateLinkErrorBody]</code></summary>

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
result = client.links.with_raw_response.update_link("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLinkErrorBody
```

**Async**

```python
result = await async_client.links.with_raw_response.update_link("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLinkErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[UpdateLinkResponse](amazon_cloud_wan/models/update_link_response.py), [UpdateLinkErrorBody](amazon_cloud_wan/errors/update_link_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateLinkResponse](amazon_cloud_wan/models/update_link_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateLinkErrorBody](amazon_cloud_wan/errors/update_link_error.py)</code>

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
<summary><code>def accept_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AcceptAttachmentResponse, AcceptAttachmentErrorBody]</code></summary>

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
result = client.operations.with_raw_response.accept_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptAttachmentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.accept_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptAttachmentErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[AcceptAttachmentResponse](amazon_cloud_wan/models/accept_attachment_response.py), [AcceptAttachmentErrorBody](amazon_cloud_wan/errors/accept_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AcceptAttachmentResponse](amazon_cloud_wan/models/accept_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AcceptAttachmentErrorBody](amazon_cloud_wan/errors/accept_attachment_error.py)</code>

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
<summary><code>def create_connect_attachment(*, body: ConnectAttachmentsRequest | ConnectAttachmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateConnectAttachmentResponse, CreateConnectAttachmentErrorBody]</code></summary>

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
result = client.operations.with_raw_response.create_connect_attachment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectAttachmentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_connect_attachment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectAttachmentErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[CreateConnectAttachmentResponse](amazon_cloud_wan/models/create_connect_attachment_response.py), [CreateConnectAttachmentErrorBody](amazon_cloud_wan/errors/create_connect_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateConnectAttachmentResponse](amazon_cloud_wan/models/create_connect_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateConnectAttachmentErrorBody](amazon_cloud_wan/errors/create_connect_attachment_error.py)</code>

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
<summary><code>def create_core_network_prefix_list_association(*, body: PrefixListRequest | PrefixListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateCoreNetworkPrefixListAssociationResponse, CreateCoreNetworkPrefixListAssociationErrorBody]</code></summary>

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
result = client.operations.with_raw_response.create_core_network_prefix_list_association()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCoreNetworkPrefixListAssociationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCoreNetworkPrefixListAssociationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_core_network_prefix_list_association()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCoreNetworkPrefixListAssociationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCoreNetworkPrefixListAssociationErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[CreateCoreNetworkPrefixListAssociationResponse](amazon_cloud_wan/models/create_core_network_prefix_list_association_response.py), [CreateCoreNetworkPrefixListAssociationErrorBody](amazon_cloud_wan/errors/create_core_network_prefix_list_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateCoreNetworkPrefixListAssociationResponse](amazon_cloud_wan/models/create_core_network_prefix_list_association_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateCoreNetworkPrefixListAssociationErrorBody](amazon_cloud_wan/errors/create_core_network_prefix_list_association_error.py)</code>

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
<summary><code>def create_site_to_site_vpn_attachment(*, body: SiteToSiteVpnAttachmentsRequest | SiteToSiteVpnAttachmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSiteToSiteVpnAttachmentResponse, CreateSiteToSiteVpnAttachmentErrorBody]</code></summary>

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
result = client.operations.with_raw_response.create_site_to_site_vpn_attachment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSiteToSiteVpnAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSiteToSiteVpnAttachmentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_site_to_site_vpn_attachment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSiteToSiteVpnAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSiteToSiteVpnAttachmentErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[CreateSiteToSiteVpnAttachmentResponse](amazon_cloud_wan/models/create_site_to_site_vpn_attachment_response.py), [CreateSiteToSiteVpnAttachmentErrorBody](amazon_cloud_wan/errors/create_site_to_site_vpn_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSiteToSiteVpnAttachmentResponse](amazon_cloud_wan/models/create_site_to_site_vpn_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSiteToSiteVpnAttachmentErrorBody](amazon_cloud_wan/errors/create_site_to_site_vpn_attachment_error.py)</code>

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
<summary><code>def create_transit_gateway_peering(*, body: TransitGatewayPeeringsRequest | TransitGatewayPeeringsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateTransitGatewayPeeringResponse, CreateTransitGatewayPeeringErrorBody]</code></summary>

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
result = client.operations.with_raw_response.create_transit_gateway_peering()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateTransitGatewayPeeringResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTransitGatewayPeeringErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_transit_gateway_peering()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateTransitGatewayPeeringResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTransitGatewayPeeringErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[CreateTransitGatewayPeeringResponse](amazon_cloud_wan/models/create_transit_gateway_peering_response.py), [CreateTransitGatewayPeeringErrorBody](amazon_cloud_wan/errors/create_transit_gateway_peering_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateTransitGatewayPeeringResponse](amazon_cloud_wan/models/create_transit_gateway_peering_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateTransitGatewayPeeringErrorBody](amazon_cloud_wan/errors/create_transit_gateway_peering_error.py)</code>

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
<summary><code>def create_transit_gateway_route_table_attachment(*, body: TransitGatewayRouteTableAttachmentsRequest | TransitGatewayRouteTableAttachmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateTransitGatewayRouteTableAttachmentResponse, CreateTransitGatewayRouteTableAttachmentErrorBody]</code></summary>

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
result = client.operations.with_raw_response.create_transit_gateway_route_table_attachment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateTransitGatewayRouteTableAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTransitGatewayRouteTableAttachmentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_transit_gateway_route_table_attachment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateTransitGatewayRouteTableAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTransitGatewayRouteTableAttachmentErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[CreateTransitGatewayRouteTableAttachmentResponse](amazon_cloud_wan/models/create_transit_gateway_route_table_attachment_response.py), [CreateTransitGatewayRouteTableAttachmentErrorBody](amazon_cloud_wan/errors/create_transit_gateway_route_table_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateTransitGatewayRouteTableAttachmentResponse](amazon_cloud_wan/models/create_transit_gateway_route_table_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateTransitGatewayRouteTableAttachmentErrorBody](amazon_cloud_wan/errors/create_transit_gateway_route_table_attachment_error.py)</code>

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
<summary><code>def delete_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteAttachmentResponse, DeleteAttachmentErrorBody]</code></summary>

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
result = client.operations.with_raw_response.delete_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAttachmentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAttachmentErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DeleteAttachmentResponse](amazon_cloud_wan/models/delete_attachment_response.py), [DeleteAttachmentErrorBody](amazon_cloud_wan/errors/delete_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteAttachmentResponse](amazon_cloud_wan/models/delete_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAttachmentErrorBody](amazon_cloud_wan/errors/delete_attachment_error.py)</code>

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
<summary><code>def delete_core_network_policy_version(core_network_id: str, policy_version_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteCoreNetworkPolicyVersionResponse, DeleteCoreNetworkPolicyVersionErrorBody]</code></summary>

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
result = client.operations.with_raw_response.delete_core_network_policy_version("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteCoreNetworkPolicyVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCoreNetworkPolicyVersionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_core_network_policy_version("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteCoreNetworkPolicyVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCoreNetworkPolicyVersionErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DeleteCoreNetworkPolicyVersionResponse](amazon_cloud_wan/models/delete_core_network_policy_version_response.py), [DeleteCoreNetworkPolicyVersionErrorBody](amazon_cloud_wan/errors/delete_core_network_policy_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteCoreNetworkPolicyVersionResponse](amazon_cloud_wan/models/delete_core_network_policy_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCoreNetworkPolicyVersionErrorBody](amazon_cloud_wan/errors/delete_core_network_policy_version_error.py)</code>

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
<summary><code>def delete_peering(peering_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeletePeeringResponse, DeletePeeringErrorBody]</code></summary>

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
result = client.operations.with_raw_response.delete_peering("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePeeringResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePeeringErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_peering("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePeeringResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePeeringErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DeletePeeringResponse](amazon_cloud_wan/models/delete_peering_response.py), [DeletePeeringErrorBody](amazon_cloud_wan/errors/delete_peering_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeletePeeringResponse](amazon_cloud_wan/models/delete_peering_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeletePeeringErrorBody](amazon_cloud_wan/errors/delete_peering_error.py)</code>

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
<summary><code>def execute_core_network_change_set(core_network_id: str, policy_version_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], ExecuteCoreNetworkChangeSetErrorBody]</code></summary>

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
result = client.operations.with_raw_response.execute_core_network_change_set("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteCoreNetworkChangeSetErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.execute_core_network_change_set("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteCoreNetworkChangeSetErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;dict&#91;str, Any&#93;, [ExecuteCoreNetworkChangeSetErrorBody](amazon_cloud_wan/errors/execute_core_network_change_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[ExecuteCoreNetworkChangeSetErrorBody](amazon_cloud_wan/errors/execute_core_network_change_set_error.py)</code>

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
<summary><code>def get_connect_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConnectAttachmentResponse, GetConnectAttachmentErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_connect_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectAttachmentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_connect_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectAttachmentErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetConnectAttachmentResponse](amazon_cloud_wan/models/get_connect_attachment_response.py), [GetConnectAttachmentErrorBody](amazon_cloud_wan/errors/get_connect_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConnectAttachmentResponse](amazon_cloud_wan/models/get_connect_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConnectAttachmentErrorBody](amazon_cloud_wan/errors/get_connect_attachment_error.py)</code>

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
<summary><code>def get_core_network_change_events(core_network_id: str, policy_version_id: int, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCoreNetworkChangeEventsResponse, GetCoreNetworkChangeEventsErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_core_network_change_events("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoreNetworkChangeEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoreNetworkChangeEventsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_core_network_change_events("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoreNetworkChangeEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoreNetworkChangeEventsErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetCoreNetworkChangeEventsResponse](amazon_cloud_wan/models/get_core_network_change_events_response.py), [GetCoreNetworkChangeEventsErrorBody](amazon_cloud_wan/errors/get_core_network_change_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCoreNetworkChangeEventsResponse](amazon_cloud_wan/models/get_core_network_change_events_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCoreNetworkChangeEventsErrorBody](amazon_cloud_wan/errors/get_core_network_change_events_error.py)</code>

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
<summary><code>def get_core_network_change_set(core_network_id: str, policy_version_id: int, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCoreNetworkChangeSetResponse, GetCoreNetworkChangeSetErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_core_network_change_set("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoreNetworkChangeSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoreNetworkChangeSetErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_core_network_change_set("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoreNetworkChangeSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoreNetworkChangeSetErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetCoreNetworkChangeSetResponse](amazon_cloud_wan/models/get_core_network_change_set_response.py), [GetCoreNetworkChangeSetErrorBody](amazon_cloud_wan/errors/get_core_network_change_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCoreNetworkChangeSetResponse](amazon_cloud_wan/models/get_core_network_change_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCoreNetworkChangeSetErrorBody](amazon_cloud_wan/errors/get_core_network_change_set_error.py)</code>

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
<summary><code>def get_core_network_policy(core_network_id: str, *, policy_version_id: int | None = None, alias: AliasGetCoreNetworkPolicyOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCoreNetworkPolicyResponse, GetCoreNetworkPolicyErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_core_network_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoreNetworkPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoreNetworkPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_core_network_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoreNetworkPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoreNetworkPolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetCoreNetworkPolicyResponse](amazon_cloud_wan/models/get_core_network_policy_response.py), [GetCoreNetworkPolicyErrorBody](amazon_cloud_wan/errors/get_core_network_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCoreNetworkPolicyResponse](amazon_cloud_wan/models/get_core_network_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCoreNetworkPolicyErrorBody](amazon_cloud_wan/errors/get_core_network_policy_error.py)</code>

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
<summary><code>def get_network_resource_counts(global_network_id: str, *, resource_type: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetNetworkResourceCountsResponse, GetNetworkResourceCountsErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_network_resource_counts("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNetworkResourceCountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNetworkResourceCountsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_network_resource_counts("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNetworkResourceCountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNetworkResourceCountsErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetNetworkResourceCountsResponse](amazon_cloud_wan/models/get_network_resource_counts_response.py), [GetNetworkResourceCountsErrorBody](amazon_cloud_wan/errors/get_network_resource_counts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetNetworkResourceCountsResponse](amazon_cloud_wan/models/get_network_resource_counts_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetNetworkResourceCountsErrorBody](amazon_cloud_wan/errors/get_network_resource_counts_error.py)</code>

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
<summary><code>def get_network_resource_relationships(global_network_id: str, *, core_network_id: str | None = None, registered_gateway_arn: str | None = None, aws_region: str | None = None, account_id: str | None = None, resource_type: str | None = None, resource_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetNetworkResourceRelationshipsResponse, GetNetworkResourceRelationshipsErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_network_resource_relationships("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNetworkResourceRelationshipsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNetworkResourceRelationshipsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_network_resource_relationships("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNetworkResourceRelationshipsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNetworkResourceRelationshipsErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetNetworkResourceRelationshipsResponse](amazon_cloud_wan/models/get_network_resource_relationships_response.py), [GetNetworkResourceRelationshipsErrorBody](amazon_cloud_wan/errors/get_network_resource_relationships_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetNetworkResourceRelationshipsResponse](amazon_cloud_wan/models/get_network_resource_relationships_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetNetworkResourceRelationshipsErrorBody](amazon_cloud_wan/errors/get_network_resource_relationships_error.py)</code>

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
<summary><code>def get_network_resources(global_network_id: str, *, core_network_id: str | None = None, registered_gateway_arn: str | None = None, aws_region: str | None = None, account_id: str | None = None, resource_type: str | None = None, resource_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetNetworkResourcesResponse, GetNetworkResourcesErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_network_resources("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNetworkResourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNetworkResourcesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_network_resources("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNetworkResourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNetworkResourcesErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetNetworkResourcesResponse](amazon_cloud_wan/models/get_network_resources_response.py), [GetNetworkResourcesErrorBody](amazon_cloud_wan/errors/get_network_resources_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetNetworkResourcesResponse](amazon_cloud_wan/models/get_network_resources_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetNetworkResourcesErrorBody](amazon_cloud_wan/errors/get_network_resources_error.py)</code>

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
<summary><code>def get_network_routes(global_network_id: str, *, body: GlobalNetworksNetworkRoutesRequest | GlobalNetworksNetworkRoutesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetNetworkRoutesResponse, GetNetworkRoutesErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_network_routes("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNetworkRoutesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNetworkRoutesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_network_routes("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNetworkRoutesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNetworkRoutesErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetNetworkRoutesResponse](amazon_cloud_wan/models/get_network_routes_response.py), [GetNetworkRoutesErrorBody](amazon_cloud_wan/errors/get_network_routes_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetNetworkRoutesResponse](amazon_cloud_wan/models/get_network_routes_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetNetworkRoutesErrorBody](amazon_cloud_wan/errors/get_network_routes_error.py)</code>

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
<summary><code>def get_network_telemetry(global_network_id: str, *, core_network_id: str | None = None, registered_gateway_arn: str | None = None, aws_region: str | None = None, account_id: str | None = None, resource_type: str | None = None, resource_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetNetworkTelemetryResponse, GetNetworkTelemetryErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_network_telemetry("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNetworkTelemetryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNetworkTelemetryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_network_telemetry("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNetworkTelemetryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNetworkTelemetryErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetNetworkTelemetryResponse](amazon_cloud_wan/models/get_network_telemetry_response.py), [GetNetworkTelemetryErrorBody](amazon_cloud_wan/errors/get_network_telemetry_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetNetworkTelemetryResponse](amazon_cloud_wan/models/get_network_telemetry_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetNetworkTelemetryErrorBody](amazon_cloud_wan/errors/get_network_telemetry_error.py)</code>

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
<summary><code>def get_route_analysis(global_network_id: str, route_analysis_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRouteAnalysisResponse, GetRouteAnalysisErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_route_analysis("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRouteAnalysisResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRouteAnalysisErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_route_analysis(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRouteAnalysisResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRouteAnalysisErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetRouteAnalysisResponse](amazon_cloud_wan/models/get_route_analysis_response.py), [GetRouteAnalysisErrorBody](amazon_cloud_wan/errors/get_route_analysis_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRouteAnalysisResponse](amazon_cloud_wan/models/get_route_analysis_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRouteAnalysisErrorBody](amazon_cloud_wan/errors/get_route_analysis_error.py)</code>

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
<summary><code>def get_site_to_site_vpn_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSiteToSiteVpnAttachmentResponse, GetSiteToSiteVpnAttachmentErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_site_to_site_vpn_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSiteToSiteVpnAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSiteToSiteVpnAttachmentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_site_to_site_vpn_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSiteToSiteVpnAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSiteToSiteVpnAttachmentErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetSiteToSiteVpnAttachmentResponse](amazon_cloud_wan/models/get_site_to_site_vpn_attachment_response.py), [GetSiteToSiteVpnAttachmentErrorBody](amazon_cloud_wan/errors/get_site_to_site_vpn_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSiteToSiteVpnAttachmentResponse](amazon_cloud_wan/models/get_site_to_site_vpn_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSiteToSiteVpnAttachmentErrorBody](amazon_cloud_wan/errors/get_site_to_site_vpn_attachment_error.py)</code>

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
<summary><code>def get_transit_gateway_peering(peering_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTransitGatewayPeeringResponse, GetTransitGatewayPeeringErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_transit_gateway_peering("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTransitGatewayPeeringResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTransitGatewayPeeringErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_transit_gateway_peering("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTransitGatewayPeeringResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTransitGatewayPeeringErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetTransitGatewayPeeringResponse](amazon_cloud_wan/models/get_transit_gateway_peering_response.py), [GetTransitGatewayPeeringErrorBody](amazon_cloud_wan/errors/get_transit_gateway_peering_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTransitGatewayPeeringResponse](amazon_cloud_wan/models/get_transit_gateway_peering_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTransitGatewayPeeringErrorBody](amazon_cloud_wan/errors/get_transit_gateway_peering_error.py)</code>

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
<summary><code>def get_transit_gateway_route_table_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTransitGatewayRouteTableAttachmentResponse, GetTransitGatewayRouteTableAttachmentErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_transit_gateway_route_table_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTransitGatewayRouteTableAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTransitGatewayRouteTableAttachmentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_transit_gateway_route_table_attachment(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTransitGatewayRouteTableAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTransitGatewayRouteTableAttachmentErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetTransitGatewayRouteTableAttachmentResponse](amazon_cloud_wan/models/get_transit_gateway_route_table_attachment_response.py), [GetTransitGatewayRouteTableAttachmentErrorBody](amazon_cloud_wan/errors/get_transit_gateway_route_table_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTransitGatewayRouteTableAttachmentResponse](amazon_cloud_wan/models/get_transit_gateway_route_table_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTransitGatewayRouteTableAttachmentErrorBody](amazon_cloud_wan/errors/get_transit_gateway_route_table_attachment_error.py)</code>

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
<summary><code>def list_attachment_nat_configurations(*, body: NatConfigurationsRequest | NatConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAttachmentNatConfigurationsResponse, ListAttachmentNatConfigurationsErrorBody]</code></summary>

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
result = client.operations.with_raw_response.list_attachment_nat_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAttachmentNatConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachmentNatConfigurationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_attachment_nat_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAttachmentNatConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachmentNatConfigurationsErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[ListAttachmentNatConfigurationsResponse](amazon_cloud_wan/models/list_attachment_nat_configurations_response.py), [ListAttachmentNatConfigurationsErrorBody](amazon_cloud_wan/errors/list_attachment_nat_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAttachmentNatConfigurationsResponse](amazon_cloud_wan/models/list_attachment_nat_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAttachmentNatConfigurationsErrorBody](amazon_cloud_wan/errors/list_attachment_nat_configurations_error.py)</code>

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
<summary><code>def list_attachment_routing_policy_associations(core_network_id: str, *, attachment_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAttachmentRoutingPolicyAssociationsResponse, ListAttachmentRoutingPolicyAssociationsErrorBody]</code></summary>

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
result = client.operations.with_raw_response.list_attachment_routing_policy_associations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAttachmentRoutingPolicyAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachmentRoutingPolicyAssociationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_attachment_routing_policy_associations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAttachmentRoutingPolicyAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachmentRoutingPolicyAssociationsErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[ListAttachmentRoutingPolicyAssociationsResponse](amazon_cloud_wan/models/list_attachment_routing_policy_associations_response.py), [ListAttachmentRoutingPolicyAssociationsErrorBody](amazon_cloud_wan/errors/list_attachment_routing_policy_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAttachmentRoutingPolicyAssociationsResponse](amazon_cloud_wan/models/list_attachment_routing_policy_associations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAttachmentRoutingPolicyAssociationsErrorBody](amazon_cloud_wan/errors/list_attachment_routing_policy_associations_error.py)</code>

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
<summary><code>def list_attachments(*, core_network_id: str | None = None, attachment_type: AttachmentTypeListAttachmentsOrStr | None = None, edge_location: str | None = None, state: StateListAttachmentsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAttachmentsResponse, ListAttachmentsErrorBody]</code></summary>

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
result = client.operations.with_raw_response.list_attachments()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAttachmentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachmentsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_attachments()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAttachmentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachmentsErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[ListAttachmentsResponse](amazon_cloud_wan/models/list_attachments_response.py), [ListAttachmentsErrorBody](amazon_cloud_wan/errors/list_attachments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAttachmentsResponse](amazon_cloud_wan/models/list_attachments_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAttachmentsErrorBody](amazon_cloud_wan/errors/list_attachments_error.py)</code>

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
<summary><code>def list_core_network_policy_versions(core_network_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCoreNetworkPolicyVersionsResponse, ListCoreNetworkPolicyVersionsErrorBody]</code></summary>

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
result = client.operations.with_raw_response.list_core_network_policy_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoreNetworkPolicyVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoreNetworkPolicyVersionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_core_network_policy_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoreNetworkPolicyVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoreNetworkPolicyVersionsErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[ListCoreNetworkPolicyVersionsResponse](amazon_cloud_wan/models/list_core_network_policy_versions_response.py), [ListCoreNetworkPolicyVersionsErrorBody](amazon_cloud_wan/errors/list_core_network_policy_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCoreNetworkPolicyVersionsResponse](amazon_cloud_wan/models/list_core_network_policy_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCoreNetworkPolicyVersionsErrorBody](amazon_cloud_wan/errors/list_core_network_policy_versions_error.py)</code>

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
<summary><code>def list_core_network_prefix_list_associations(core_network_id: str, *, prefix_list_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCoreNetworkPrefixListAssociationsResponse, ListCoreNetworkPrefixListAssociationsErrorBody]</code></summary>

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
result = client.operations.with_raw_response.list_core_network_prefix_list_associations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoreNetworkPrefixListAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoreNetworkPrefixListAssociationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_core_network_prefix_list_associations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoreNetworkPrefixListAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoreNetworkPrefixListAssociationsErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[ListCoreNetworkPrefixListAssociationsResponse](amazon_cloud_wan/models/list_core_network_prefix_list_associations_response.py), [ListCoreNetworkPrefixListAssociationsErrorBody](amazon_cloud_wan/errors/list_core_network_prefix_list_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCoreNetworkPrefixListAssociationsResponse](amazon_cloud_wan/models/list_core_network_prefix_list_associations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCoreNetworkPrefixListAssociationsErrorBody](amazon_cloud_wan/errors/list_core_network_prefix_list_associations_error.py)</code>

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
<summary><code>def list_core_network_routing_information(core_network_id: str, *, max_results: int | None = None, next_token: str | None = None, body: CoreNetworksCoreNetworkRoutingInformationRequest | CoreNetworksCoreNetworkRoutingInformationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCoreNetworkRoutingInformationResponse, ListCoreNetworkRoutingInformationErrorBody]</code></summary>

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
result = client.operations.with_raw_response.list_core_network_routing_information("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoreNetworkRoutingInformationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoreNetworkRoutingInformationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_core_network_routing_information("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoreNetworkRoutingInformationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoreNetworkRoutingInformationErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[ListCoreNetworkRoutingInformationResponse](amazon_cloud_wan/models/list_core_network_routing_information_response.py), [ListCoreNetworkRoutingInformationErrorBody](amazon_cloud_wan/errors/list_core_network_routing_information_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCoreNetworkRoutingInformationResponse](amazon_cloud_wan/models/list_core_network_routing_information_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCoreNetworkRoutingInformationErrorBody](amazon_cloud_wan/errors/list_core_network_routing_information_error.py)</code>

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
<summary><code>def list_organization_service_access_status(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListOrganizationServiceAccessStatusResponse, RawError]</code></summary>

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
result = client.operations.with_raw_response.list_organization_service_access_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOrganizationServiceAccessStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_organization_service_access_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOrganizationServiceAccessStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[ListOrganizationServiceAccessStatusResponse](amazon_cloud_wan/models/list_organization_service_access_status_response.py), [RawError](amazon_cloud_wan/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListOrganizationServiceAccessStatusResponse](amazon_cloud_wan/models/list_organization_service_access_status_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_cloud_wan/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_peerings(*, core_network_id: str | None = None, peering_type: PeeringTypeListPeeringsOrStr | None = None, edge_location: str | None = None, state: StateListPeeringsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPeeringsResponse, ListPeeringsErrorBody]</code></summary>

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
result = client.operations.with_raw_response.list_peerings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPeeringsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPeeringsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_peerings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPeeringsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPeeringsErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[ListPeeringsResponse](amazon_cloud_wan/models/list_peerings_response.py), [ListPeeringsErrorBody](amazon_cloud_wan/errors/list_peerings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPeeringsResponse](amazon_cloud_wan/models/list_peerings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPeeringsErrorBody](amazon_cloud_wan/errors/list_peerings_error.py)</code>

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
<summary><code>def put_attachment_routing_policy_label(*, body: RoutingPolicyLabelRequest | RoutingPolicyLabelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutAttachmentRoutingPolicyLabelResponse, PutAttachmentRoutingPolicyLabelErrorBody]</code></summary>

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
result = client.operations.with_raw_response.put_attachment_routing_policy_label()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutAttachmentRoutingPolicyLabelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAttachmentRoutingPolicyLabelErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_attachment_routing_policy_label()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutAttachmentRoutingPolicyLabelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAttachmentRoutingPolicyLabelErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[PutAttachmentRoutingPolicyLabelResponse](amazon_cloud_wan/models/put_attachment_routing_policy_label_response.py), [PutAttachmentRoutingPolicyLabelErrorBody](amazon_cloud_wan/errors/put_attachment_routing_policy_label_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutAttachmentRoutingPolicyLabelResponse](amazon_cloud_wan/models/put_attachment_routing_policy_label_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutAttachmentRoutingPolicyLabelErrorBody](amazon_cloud_wan/errors/put_attachment_routing_policy_label_error.py)</code>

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
<summary><code>def put_core_network_policy(core_network_id: str, *, body: CoreNetworksCoreNetworkPolicyRequest | CoreNetworksCoreNetworkPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutCoreNetworkPolicyResponse, PutCoreNetworkPolicyErrorBody]</code></summary>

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
result = client.operations.with_raw_response.put_core_network_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutCoreNetworkPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutCoreNetworkPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_core_network_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutCoreNetworkPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutCoreNetworkPolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[PutCoreNetworkPolicyResponse](amazon_cloud_wan/models/put_core_network_policy_response.py), [PutCoreNetworkPolicyErrorBody](amazon_cloud_wan/errors/put_core_network_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutCoreNetworkPolicyResponse](amazon_cloud_wan/models/put_core_network_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutCoreNetworkPolicyErrorBody](amazon_cloud_wan/errors/put_core_network_policy_error.py)</code>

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
<summary><code>def reject_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RejectAttachmentResponse, RejectAttachmentErrorBody]</code></summary>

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
result = client.operations.with_raw_response.reject_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RejectAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectAttachmentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reject_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RejectAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectAttachmentErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[RejectAttachmentResponse](amazon_cloud_wan/models/reject_attachment_response.py), [RejectAttachmentErrorBody](amazon_cloud_wan/errors/reject_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RejectAttachmentResponse](amazon_cloud_wan/models/reject_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RejectAttachmentErrorBody](amazon_cloud_wan/errors/reject_attachment_error.py)</code>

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
<summary><code>def remove_attachment_routing_policy_label(core_network_id: str, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RemoveAttachmentRoutingPolicyLabelResponse, RemoveAttachmentRoutingPolicyLabelErrorBody]</code></summary>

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
result = client.operations.with_raw_response.remove_attachment_routing_policy_label(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RemoveAttachmentRoutingPolicyLabelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveAttachmentRoutingPolicyLabelErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.remove_attachment_routing_policy_label(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RemoveAttachmentRoutingPolicyLabelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveAttachmentRoutingPolicyLabelErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[RemoveAttachmentRoutingPolicyLabelResponse](amazon_cloud_wan/models/remove_attachment_routing_policy_label_response.py), [RemoveAttachmentRoutingPolicyLabelErrorBody](amazon_cloud_wan/errors/remove_attachment_routing_policy_label_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RemoveAttachmentRoutingPolicyLabelResponse](amazon_cloud_wan/models/remove_attachment_routing_policy_label_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RemoveAttachmentRoutingPolicyLabelErrorBody](amazon_cloud_wan/errors/remove_attachment_routing_policy_label_error.py)</code>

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
<summary><code>def restore_core_network_policy_version(core_network_id: str, policy_version_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RestoreCoreNetworkPolicyVersionResponse, RestoreCoreNetworkPolicyVersionErrorBody]</code></summary>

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
result = client.operations.with_raw_response.restore_core_network_policy_version("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestoreCoreNetworkPolicyVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreCoreNetworkPolicyVersionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.restore_core_network_policy_version("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestoreCoreNetworkPolicyVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreCoreNetworkPolicyVersionErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[RestoreCoreNetworkPolicyVersionResponse](amazon_cloud_wan/models/restore_core_network_policy_version_response.py), [RestoreCoreNetworkPolicyVersionErrorBody](amazon_cloud_wan/errors/restore_core_network_policy_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RestoreCoreNetworkPolicyVersionResponse](amazon_cloud_wan/models/restore_core_network_policy_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RestoreCoreNetworkPolicyVersionErrorBody](amazon_cloud_wan/errors/restore_core_network_policy_version_error.py)</code>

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
<summary><code>def start_organization_service_access_update(*, body: OrganizationsServiceAccessRequest | OrganizationsServiceAccessRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartOrganizationServiceAccessUpdateResponse, StartOrganizationServiceAccessUpdateErrorBody]</code></summary>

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
result = client.operations.with_raw_response.start_organization_service_access_update()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartOrganizationServiceAccessUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartOrganizationServiceAccessUpdateErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_organization_service_access_update()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartOrganizationServiceAccessUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartOrganizationServiceAccessUpdateErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[StartOrganizationServiceAccessUpdateResponse](amazon_cloud_wan/models/start_organization_service_access_update_response.py), [StartOrganizationServiceAccessUpdateErrorBody](amazon_cloud_wan/errors/start_organization_service_access_update_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartOrganizationServiceAccessUpdateResponse](amazon_cloud_wan/models/start_organization_service_access_update_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartOrganizationServiceAccessUpdateErrorBody](amazon_cloud_wan/errors/start_organization_service_access_update_error.py)</code>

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
<summary><code>def start_route_analysis(global_network_id: str, *, body: GlobalNetworksRouteAnalysesRequest | GlobalNetworksRouteAnalysesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartRouteAnalysisResponse, StartRouteAnalysisErrorBody]</code></summary>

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
result = client.operations.with_raw_response.start_route_analysis("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartRouteAnalysisResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartRouteAnalysisErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_route_analysis("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartRouteAnalysisResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartRouteAnalysisErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[StartRouteAnalysisResponse](amazon_cloud_wan/models/start_route_analysis_response.py), [StartRouteAnalysisErrorBody](amazon_cloud_wan/errors/start_route_analysis_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartRouteAnalysisResponse](amazon_cloud_wan/models/start_route_analysis_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartRouteAnalysisErrorBody](amazon_cloud_wan/errors/start_route_analysis_error.py)</code>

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
<summary><code>def update_attachment_nat_configuration(attachment_id: str, *, body: AttachmentsNatConfigurationRequest | AttachmentsNatConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateAttachmentNatConfigurationResponse, UpdateAttachmentNatConfigurationErrorBody]</code></summary>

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
result = client.operations.with_raw_response.update_attachment_nat_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAttachmentNatConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAttachmentNatConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_attachment_nat_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAttachmentNatConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAttachmentNatConfigurationErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[UpdateAttachmentNatConfigurationResponse](amazon_cloud_wan/models/update_attachment_nat_configuration_response.py), [UpdateAttachmentNatConfigurationErrorBody](amazon_cloud_wan/errors/update_attachment_nat_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateAttachmentNatConfigurationResponse](amazon_cloud_wan/models/update_attachment_nat_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAttachmentNatConfigurationErrorBody](amazon_cloud_wan/errors/update_attachment_nat_configuration_error.py)</code>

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
<summary><code>def update_network_resource_metadata(global_network_id: str, resource_arn: str, *, body: GlobalNetworksNetworkResourcesMetadataRequest | GlobalNetworksNetworkResourcesMetadataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateNetworkResourceMetadataResponse, UpdateNetworkResourceMetadataErrorBody]</code></summary>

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
result = client.operations.with_raw_response.update_network_resource_metadata(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateNetworkResourceMetadataResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNetworkResourceMetadataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_network_resource_metadata(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateNetworkResourceMetadataResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNetworkResourceMetadataErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[UpdateNetworkResourceMetadataResponse](amazon_cloud_wan/models/update_network_resource_metadata_response.py), [UpdateNetworkResourceMetadataErrorBody](amazon_cloud_wan/errors/update_network_resource_metadata_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateNetworkResourceMetadataResponse](amazon_cloud_wan/models/update_network_resource_metadata_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateNetworkResourceMetadataErrorBody](amazon_cloud_wan/errors/update_network_resource_metadata_error.py)</code>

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
<summary><code>def delete_resource_policy(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteResourcePolicyErrorBody]</code></summary>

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
result = client.resource_policy.with_raw_response.delete_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.resource_policy.with_raw_response.delete_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteResourcePolicyErrorBody](amazon_cloud_wan/errors/delete_resource_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteResourcePolicyErrorBody](amazon_cloud_wan/errors/delete_resource_policy_error.py)</code>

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
<summary><code>def get_resource_policy(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetResourcePolicyResponse, GetResourcePolicyErrorBody]</code></summary>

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
result = client.resource_policy.with_raw_response.get_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetResourcePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.resource_policy.with_raw_response.get_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetResourcePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetResourcePolicyResponse](amazon_cloud_wan/models/get_resource_policy_response.py), [GetResourcePolicyErrorBody](amazon_cloud_wan/errors/get_resource_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetResourcePolicyResponse](amazon_cloud_wan/models/get_resource_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetResourcePolicyErrorBody](amazon_cloud_wan/errors/get_resource_policy_error.py)</code>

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
<summary><code>def put_resource_policy(resource_arn: str, *, body: ResourcePolicyRequest | ResourcePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], PutResourcePolicyErrorBody]</code></summary>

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
result = client.resource_policy.with_raw_response.put_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.resource_policy.with_raw_response.put_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;dict&#91;str, Any&#93;, [PutResourcePolicyErrorBody](amazon_cloud_wan/errors/put_resource_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[PutResourcePolicyErrorBody](amazon_cloud_wan/errors/put_resource_policy_error.py)</code>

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
<summary><code>def create_site(global_network_id: str, *, body: GlobalNetworksSitesRequest | GlobalNetworksSitesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSiteResponse, CreateSiteErrorBody]</code></summary>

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
result = client.sites.with_raw_response.create_site("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSiteResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSiteErrorBody
```

**Async**

```python
result = await async_client.sites.with_raw_response.create_site("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSiteResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSiteErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[CreateSiteResponse](amazon_cloud_wan/models/create_site_response.py), [CreateSiteErrorBody](amazon_cloud_wan/errors/create_site_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSiteResponse](amazon_cloud_wan/models/create_site_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSiteErrorBody](amazon_cloud_wan/errors/create_site_error.py)</code>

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
<summary><code>def delete_site(global_network_id: str, site_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteSiteResponse, DeleteSiteErrorBody]</code></summary>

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
result = client.sites.with_raw_response.delete_site("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteSiteResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSiteErrorBody
```

**Async**

```python
result = await async_client.sites.with_raw_response.delete_site("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteSiteResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSiteErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DeleteSiteResponse](amazon_cloud_wan/models/delete_site_response.py), [DeleteSiteErrorBody](amazon_cloud_wan/errors/delete_site_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteSiteResponse](amazon_cloud_wan/models/delete_site_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteSiteErrorBody](amazon_cloud_wan/errors/delete_site_error.py)</code>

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
<summary><code>def get_sites(global_network_id: str, *, site_ids: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSitesResponse, GetSitesErrorBody]</code></summary>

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
result = client.sites.with_raw_response.get_sites("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSitesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSitesErrorBody
```

**Async**

```python
result = await async_client.sites.with_raw_response.get_sites("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSitesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSitesErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetSitesResponse](amazon_cloud_wan/models/get_sites_response.py), [GetSitesErrorBody](amazon_cloud_wan/errors/get_sites_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSitesResponse](amazon_cloud_wan/models/get_sites_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSitesErrorBody](amazon_cloud_wan/errors/get_sites_error.py)</code>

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
<summary><code>def update_site(global_network_id: str, site_id: str, *, body: GlobalNetworksSitesRequestUpdateSite | GlobalNetworksSitesRequestUpdateSiteDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateSiteResponse, UpdateSiteErrorBody]</code></summary>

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
result = client.sites.with_raw_response.update_site("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSiteResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSiteErrorBody
```

**Async**

```python
result = await async_client.sites.with_raw_response.update_site("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSiteResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSiteErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[UpdateSiteResponse](amazon_cloud_wan/models/update_site_response.py), [UpdateSiteErrorBody](amazon_cloud_wan/errors/update_site_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateSiteResponse](amazon_cloud_wan/models/update_site_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateSiteErrorBody](amazon_cloud_wan/errors/update_site_error.py)</code>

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
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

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
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[ListTagsForResourceResponse](amazon_cloud_wan/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_cloud_wan/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_cloud_wan/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_cloud_wan/errors/list_tags_for_resource_error.py)</code>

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
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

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
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_cloud_wan/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_cloud_wan/errors/tag_resource_error.py)</code>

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
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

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
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_cloud_wan/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_cloud_wan/errors/untag_resource_error.py)</code>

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
<summary><code>def associate_transit_gateway_connect_peer(global_network_id: str, *, body: GlobalNetworksTransitGatewayConnectPeerAssociationsRequest | GlobalNetworksTransitGatewayConnectPeerAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociateTransitGatewayConnectPeerResponse, AssociateTransitGatewayConnectPeerErrorBody]</code></summary>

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
result = client.transit_gateway_connect_peer_associations.with_raw_response.associate_transit_gateway_connect_peer(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateTransitGatewayConnectPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateTransitGatewayConnectPeerErrorBody
```

**Async**

```python
result = await async_client.transit_gateway_connect_peer_associations.with_raw_response.associate_transit_gateway_connect_peer(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateTransitGatewayConnectPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateTransitGatewayConnectPeerErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[AssociateTransitGatewayConnectPeerResponse](amazon_cloud_wan/models/associate_transit_gateway_connect_peer_response.py), [AssociateTransitGatewayConnectPeerErrorBody](amazon_cloud_wan/errors/associate_transit_gateway_connect_peer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociateTransitGatewayConnectPeerResponse](amazon_cloud_wan/models/associate_transit_gateway_connect_peer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociateTransitGatewayConnectPeerErrorBody](amazon_cloud_wan/errors/associate_transit_gateway_connect_peer_error.py)</code>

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
<summary><code>def disassociate_transit_gateway_connect_peer(global_network_id: str, transit_gateway_connect_peer_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociateTransitGatewayConnectPeerResponse, DisassociateTransitGatewayConnectPeerErrorBody]</code></summary>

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
result = client.transit_gateway_connect_peer_associations.with_raw_response.disassociate_transit_gateway_connect_peer(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateTransitGatewayConnectPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateTransitGatewayConnectPeerErrorBody
```

**Async**

```python
result = await async_client.transit_gateway_connect_peer_associations.with_raw_response.disassociate_transit_gateway_connect_peer(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateTransitGatewayConnectPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateTransitGatewayConnectPeerErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DisassociateTransitGatewayConnectPeerResponse](amazon_cloud_wan/models/disassociate_transit_gateway_connect_peer_response.py), [DisassociateTransitGatewayConnectPeerErrorBody](amazon_cloud_wan/errors/disassociate_transit_gateway_connect_peer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociateTransitGatewayConnectPeerResponse](amazon_cloud_wan/models/disassociate_transit_gateway_connect_peer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateTransitGatewayConnectPeerErrorBody](amazon_cloud_wan/errors/disassociate_transit_gateway_connect_peer_error.py)</code>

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
<summary><code>def get_transit_gateway_connect_peer_associations(global_network_id: str, *, transit_gateway_connect_peer_arns: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTransitGatewayConnectPeerAssociationsResponse, GetTransitGatewayConnectPeerAssociationsErrorBody]</code></summary>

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
result = client.transit_gateway_connect_peer_associations.with_raw_response.get_transit_gateway_connect_peer_associations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTransitGatewayConnectPeerAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTransitGatewayConnectPeerAssociationsErrorBody
```

**Async**

```python
result = await async_client.transit_gateway_connect_peer_associations.with_raw_response.get_transit_gateway_connect_peer_associations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTransitGatewayConnectPeerAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTransitGatewayConnectPeerAssociationsErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetTransitGatewayConnectPeerAssociationsResponse](amazon_cloud_wan/models/get_transit_gateway_connect_peer_associations_response.py), [GetTransitGatewayConnectPeerAssociationsErrorBody](amazon_cloud_wan/errors/get_transit_gateway_connect_peer_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTransitGatewayConnectPeerAssociationsResponse](amazon_cloud_wan/models/get_transit_gateway_connect_peer_associations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTransitGatewayConnectPeerAssociationsErrorBody](amazon_cloud_wan/errors/get_transit_gateway_connect_peer_associations_error.py)</code>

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
<summary><code>def deregister_transit_gateway(global_network_id: str, transit_gateway_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeregisterTransitGatewayResponse, DeregisterTransitGatewayErrorBody]</code></summary>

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
result = client.transit_gateway_registrations.with_raw_response.deregister_transit_gateway(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeregisterTransitGatewayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterTransitGatewayErrorBody
```

**Async**

```python
result = await async_client.transit_gateway_registrations.with_raw_response.deregister_transit_gateway(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeregisterTransitGatewayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterTransitGatewayErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[DeregisterTransitGatewayResponse](amazon_cloud_wan/models/deregister_transit_gateway_response.py), [DeregisterTransitGatewayErrorBody](amazon_cloud_wan/errors/deregister_transit_gateway_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeregisterTransitGatewayResponse](amazon_cloud_wan/models/deregister_transit_gateway_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeregisterTransitGatewayErrorBody](amazon_cloud_wan/errors/deregister_transit_gateway_error.py)</code>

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
<summary><code>def get_transit_gateway_registrations(global_network_id: str, *, transit_gateway_arns: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTransitGatewayRegistrationsResponse, GetTransitGatewayRegistrationsErrorBody]</code></summary>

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
result = client.transit_gateway_registrations.with_raw_response.get_transit_gateway_registrations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTransitGatewayRegistrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTransitGatewayRegistrationsErrorBody
```

**Async**

```python
result = await async_client.transit_gateway_registrations.with_raw_response.get_transit_gateway_registrations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTransitGatewayRegistrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTransitGatewayRegistrationsErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetTransitGatewayRegistrationsResponse](amazon_cloud_wan/models/get_transit_gateway_registrations_response.py), [GetTransitGatewayRegistrationsErrorBody](amazon_cloud_wan/errors/get_transit_gateway_registrations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTransitGatewayRegistrationsResponse](amazon_cloud_wan/models/get_transit_gateway_registrations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTransitGatewayRegistrationsErrorBody](amazon_cloud_wan/errors/get_transit_gateway_registrations_error.py)</code>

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
<summary><code>def register_transit_gateway(global_network_id: str, *, body: GlobalNetworksTransitGatewayRegistrationsRequest | GlobalNetworksTransitGatewayRegistrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RegisterTransitGatewayResponse, RegisterTransitGatewayErrorBody]</code></summary>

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
result = client.transit_gateway_registrations.with_raw_response.register_transit_gateway("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterTransitGatewayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterTransitGatewayErrorBody
```

**Async**

```python
result = await async_client.transit_gateway_registrations.with_raw_response.register_transit_gateway(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterTransitGatewayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterTransitGatewayErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[RegisterTransitGatewayResponse](amazon_cloud_wan/models/register_transit_gateway_response.py), [RegisterTransitGatewayErrorBody](amazon_cloud_wan/errors/register_transit_gateway_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RegisterTransitGatewayResponse](amazon_cloud_wan/models/register_transit_gateway_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RegisterTransitGatewayErrorBody](amazon_cloud_wan/errors/register_transit_gateway_error.py)</code>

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
<summary><code>def create_vpc_attachment(*, body: VpcAttachmentsRequest | VpcAttachmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateVpcAttachmentResponse, CreateVpcAttachmentErrorBody]</code></summary>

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
result = client.vpc_attachments.with_raw_response.create_vpc_attachment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateVpcAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcAttachmentErrorBody
```

**Async**

```python
result = await async_client.vpc_attachments.with_raw_response.create_vpc_attachment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateVpcAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcAttachmentErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[CreateVpcAttachmentResponse](amazon_cloud_wan/models/create_vpc_attachment_response.py), [CreateVpcAttachmentErrorBody](amazon_cloud_wan/errors/create_vpc_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateVpcAttachmentResponse](amazon_cloud_wan/models/create_vpc_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateVpcAttachmentErrorBody](amazon_cloud_wan/errors/create_vpc_attachment_error.py)</code>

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
<summary><code>def get_vpc_attachment(attachment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetVpcAttachmentResponse, GetVpcAttachmentErrorBody]</code></summary>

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
result = client.vpc_attachments.with_raw_response.get_vpc_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetVpcAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVpcAttachmentErrorBody
```

**Async**

```python
result = await async_client.vpc_attachments.with_raw_response.get_vpc_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetVpcAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVpcAttachmentErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[GetVpcAttachmentResponse](amazon_cloud_wan/models/get_vpc_attachment_response.py), [GetVpcAttachmentErrorBody](amazon_cloud_wan/errors/get_vpc_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetVpcAttachmentResponse](amazon_cloud_wan/models/get_vpc_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetVpcAttachmentErrorBody](amazon_cloud_wan/errors/get_vpc_attachment_error.py)</code>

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
<summary><code>def update_vpc_attachment(attachment_id: str, *, body: VpcAttachmentsRequestUpdateVpcAttachment | VpcAttachmentsRequestUpdateVpcAttachmentDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateVpcAttachmentResponse, UpdateVpcAttachmentErrorBody]</code></summary>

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
result = client.vpc_attachments.with_raw_response.update_vpc_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateVpcAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVpcAttachmentErrorBody
```

**Async**

```python
result = await async_client.vpc_attachments.with_raw_response.update_vpc_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateVpcAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVpcAttachmentErrorBody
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

**Returns**: <code>[ApiResult](amazon_cloud_wan/core/results.py)&#91;[UpdateVpcAttachmentResponse](amazon_cloud_wan/models/update_vpc_attachment_response.py), [UpdateVpcAttachmentErrorBody](amazon_cloud_wan/errors/update_vpc_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateVpcAttachmentResponse](amazon_cloud_wan/models/update_vpc_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateVpcAttachmentErrorBody](amazon_cloud_wan/errors/update_vpc_attachment_error.py)</code>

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

