from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.accept_attachment_error import AcceptAttachmentErrorBody, accept_attachment_error_mapper
from ..errors.create_connect_attachment_error import (
    CreateConnectAttachmentErrorBody,
    create_connect_attachment_error_mapper,
)
from ..errors.create_core_network_prefix_list_association_error import (
    CreateCoreNetworkPrefixListAssociationErrorBody,
    create_core_network_prefix_list_association_error_mapper,
)
from ..errors.create_site_to_site_vpn_attachment_error import (
    CreateSiteToSiteVpnAttachmentErrorBody,
    create_site_to_site_vpn_attachment_error_mapper,
)
from ..errors.create_transit_gateway_peering_error import (
    CreateTransitGatewayPeeringErrorBody,
    create_transit_gateway_peering_error_mapper,
)
from ..errors.create_transit_gateway_route_table_attachment_error import (
    CreateTransitGatewayRouteTableAttachmentErrorBody,
    create_transit_gateway_route_table_attachment_error_mapper,
)
from ..errors.delete_attachment_error import DeleteAttachmentErrorBody, delete_attachment_error_mapper
from ..errors.delete_core_network_policy_version_error import (
    DeleteCoreNetworkPolicyVersionErrorBody,
    delete_core_network_policy_version_error_mapper,
)
from ..errors.delete_peering_error import DeletePeeringErrorBody, delete_peering_error_mapper
from ..errors.execute_core_network_change_set_error import (
    ExecuteCoreNetworkChangeSetErrorBody,
    execute_core_network_change_set_error_mapper,
)
from ..errors.get_connect_attachment_error import GetConnectAttachmentErrorBody, get_connect_attachment_error_mapper
from ..errors.get_core_network_change_events_error import (
    GetCoreNetworkChangeEventsErrorBody,
    get_core_network_change_events_error_mapper,
)
from ..errors.get_core_network_change_set_error import (
    GetCoreNetworkChangeSetErrorBody,
    get_core_network_change_set_error_mapper,
)
from ..errors.get_core_network_policy_error import GetCoreNetworkPolicyErrorBody, get_core_network_policy_error_mapper
from ..errors.get_network_resource_counts_error import (
    GetNetworkResourceCountsErrorBody,
    get_network_resource_counts_error_mapper,
)
from ..errors.get_network_resource_relationships_error import (
    GetNetworkResourceRelationshipsErrorBody,
    get_network_resource_relationships_error_mapper,
)
from ..errors.get_network_resources_error import GetNetworkResourcesErrorBody, get_network_resources_error_mapper
from ..errors.get_network_routes_error import GetNetworkRoutesErrorBody, get_network_routes_error_mapper
from ..errors.get_network_telemetry_error import GetNetworkTelemetryErrorBody, get_network_telemetry_error_mapper
from ..errors.get_route_analysis_error import GetRouteAnalysisErrorBody, get_route_analysis_error_mapper
from ..errors.get_site_to_site_vpn_attachment_error import (
    GetSiteToSiteVpnAttachmentErrorBody,
    get_site_to_site_vpn_attachment_error_mapper,
)
from ..errors.get_transit_gateway_peering_error import (
    GetTransitGatewayPeeringErrorBody,
    get_transit_gateway_peering_error_mapper,
)
from ..errors.get_transit_gateway_route_table_attachment_error import (
    GetTransitGatewayRouteTableAttachmentErrorBody,
    get_transit_gateway_route_table_attachment_error_mapper,
)
from ..errors.list_attachment_nat_configurations_error import (
    ListAttachmentNatConfigurationsErrorBody,
    list_attachment_nat_configurations_error_mapper,
)
from ..errors.list_attachment_routing_policy_associations_error import (
    ListAttachmentRoutingPolicyAssociationsErrorBody,
    list_attachment_routing_policy_associations_error_mapper,
)
from ..errors.list_attachments_error import ListAttachmentsErrorBody, list_attachments_error_mapper
from ..errors.list_core_network_policy_versions_error import (
    ListCoreNetworkPolicyVersionsErrorBody,
    list_core_network_policy_versions_error_mapper,
)
from ..errors.list_core_network_prefix_list_associations_error import (
    ListCoreNetworkPrefixListAssociationsErrorBody,
    list_core_network_prefix_list_associations_error_mapper,
)
from ..errors.list_core_network_routing_information_error import (
    ListCoreNetworkRoutingInformationErrorBody,
    list_core_network_routing_information_error_mapper,
)
from ..errors.list_peerings_error import ListPeeringsErrorBody, list_peerings_error_mapper
from ..errors.put_attachment_routing_policy_label_error import (
    PutAttachmentRoutingPolicyLabelErrorBody,
    put_attachment_routing_policy_label_error_mapper,
)
from ..errors.put_core_network_policy_error import PutCoreNetworkPolicyErrorBody, put_core_network_policy_error_mapper
from ..errors.reject_attachment_error import RejectAttachmentErrorBody, reject_attachment_error_mapper
from ..errors.remove_attachment_routing_policy_label_error import (
    RemoveAttachmentRoutingPolicyLabelErrorBody,
    remove_attachment_routing_policy_label_error_mapper,
)
from ..errors.restore_core_network_policy_version_error import (
    RestoreCoreNetworkPolicyVersionErrorBody,
    restore_core_network_policy_version_error_mapper,
)
from ..errors.start_organization_service_access_update_error import (
    StartOrganizationServiceAccessUpdateErrorBody,
    start_organization_service_access_update_error_mapper,
)
from ..errors.start_route_analysis_error import StartRouteAnalysisErrorBody, start_route_analysis_error_mapper
from ..errors.update_attachment_nat_configuration_error import (
    UpdateAttachmentNatConfigurationErrorBody,
    update_attachment_nat_configuration_error_mapper,
)
from ..errors.update_network_resource_metadata_error import (
    UpdateNetworkResourceMetadataErrorBody,
    update_network_resource_metadata_error_mapper,
)
from ..models.accept_attachment_response import AcceptAttachmentResponse
from ..models.attachments_nat_configuration_request import (
    AttachmentsNatConfigurationRequest,
    AttachmentsNatConfigurationRequestDict,
)
from ..models.connect_attachments_request import ConnectAttachmentsRequest, ConnectAttachmentsRequestDict
from ..models.core_networks_core_network_policy_request import (
    CoreNetworksCoreNetworkPolicyRequest,
    CoreNetworksCoreNetworkPolicyRequestDict,
)
from ..models.core_networks_core_network_routing_information_request import (
    CoreNetworksCoreNetworkRoutingInformationRequest,
    CoreNetworksCoreNetworkRoutingInformationRequestDict,
)
from ..models.create_connect_attachment_response import CreateConnectAttachmentResponse
from ..models.create_core_network_prefix_list_association_response import CreateCoreNetworkPrefixListAssociationResponse
from ..models.create_site_to_site_vpn_attachment_response import CreateSiteToSiteVpnAttachmentResponse
from ..models.create_transit_gateway_peering_response import CreateTransitGatewayPeeringResponse
from ..models.create_transit_gateway_route_table_attachment_response import (
    CreateTransitGatewayRouteTableAttachmentResponse,
)
from ..models.delete_attachment_response import DeleteAttachmentResponse
from ..models.delete_core_network_policy_version_response import DeleteCoreNetworkPolicyVersionResponse
from ..models.delete_peering_response import DeletePeeringResponse
from ..models.enums.alias_get_core_network_policy import AliasGetCoreNetworkPolicyOrStr
from ..models.enums.attachment_type_list_attachments import AttachmentTypeListAttachmentsOrStr
from ..models.enums.peering_type_list_peerings import PeeringTypeListPeeringsOrStr
from ..models.enums.state_list_attachments import StateListAttachmentsOrStr
from ..models.enums.state_list_peerings import StateListPeeringsOrStr
from ..models.get_connect_attachment_response import GetConnectAttachmentResponse
from ..models.get_core_network_change_events_response import GetCoreNetworkChangeEventsResponse
from ..models.get_core_network_change_set_response import GetCoreNetworkChangeSetResponse
from ..models.get_core_network_policy_response import GetCoreNetworkPolicyResponse
from ..models.get_network_resource_counts_response import GetNetworkResourceCountsResponse
from ..models.get_network_resource_relationships_response import GetNetworkResourceRelationshipsResponse
from ..models.get_network_resources_response import GetNetworkResourcesResponse
from ..models.get_network_routes_response import GetNetworkRoutesResponse
from ..models.get_network_telemetry_response import GetNetworkTelemetryResponse
from ..models.get_route_analysis_response import GetRouteAnalysisResponse
from ..models.get_site_to_site_vpn_attachment_response import GetSiteToSiteVpnAttachmentResponse
from ..models.get_transit_gateway_peering_response import GetTransitGatewayPeeringResponse
from ..models.get_transit_gateway_route_table_attachment_response import GetTransitGatewayRouteTableAttachmentResponse
from ..models.global_networks_network_resources_metadata_request import (
    GlobalNetworksNetworkResourcesMetadataRequest,
    GlobalNetworksNetworkResourcesMetadataRequestDict,
)
from ..models.global_networks_network_routes_request import (
    GlobalNetworksNetworkRoutesRequest,
    GlobalNetworksNetworkRoutesRequestDict,
)
from ..models.global_networks_route_analyses_request import (
    GlobalNetworksRouteAnalysesRequest,
    GlobalNetworksRouteAnalysesRequestDict,
)
from ..models.list_attachment_nat_configurations_response import ListAttachmentNatConfigurationsResponse
from ..models.list_attachment_routing_policy_associations_response import (
    ListAttachmentRoutingPolicyAssociationsResponse,
)
from ..models.list_attachments_response import ListAttachmentsResponse
from ..models.list_core_network_policy_versions_response import ListCoreNetworkPolicyVersionsResponse
from ..models.list_core_network_prefix_list_associations_response import ListCoreNetworkPrefixListAssociationsResponse
from ..models.list_core_network_routing_information_response import ListCoreNetworkRoutingInformationResponse
from ..models.list_organization_service_access_status_response import ListOrganizationServiceAccessStatusResponse
from ..models.list_peerings_response import ListPeeringsResponse
from ..models.nat_configurations_request import NatConfigurationsRequest, NatConfigurationsRequestDict
from ..models.organizations_service_access_request import (
    OrganizationsServiceAccessRequest,
    OrganizationsServiceAccessRequestDict,
)
from ..models.prefix_list_request import PrefixListRequest, PrefixListRequestDict
from ..models.put_attachment_routing_policy_label_response import PutAttachmentRoutingPolicyLabelResponse
from ..models.put_core_network_policy_response import PutCoreNetworkPolicyResponse
from ..models.reject_attachment_response import RejectAttachmentResponse
from ..models.remove_attachment_routing_policy_label_response import RemoveAttachmentRoutingPolicyLabelResponse
from ..models.restore_core_network_policy_version_response import RestoreCoreNetworkPolicyVersionResponse
from ..models.routing_policy_label_request import RoutingPolicyLabelRequest, RoutingPolicyLabelRequestDict
from ..models.site_to_site_vpn_attachments_request import (
    SiteToSiteVpnAttachmentsRequest,
    SiteToSiteVpnAttachmentsRequestDict,
)
from ..models.start_organization_service_access_update_response import StartOrganizationServiceAccessUpdateResponse
from ..models.start_route_analysis_response import StartRouteAnalysisResponse
from ..models.transit_gateway_peerings_request import TransitGatewayPeeringsRequest, TransitGatewayPeeringsRequestDict
from ..models.transit_gateway_route_table_attachments_request import (
    TransitGatewayRouteTableAttachmentsRequest,
    TransitGatewayRouteTableAttachmentsRequestDict,
)
from ..models.update_attachment_nat_configuration_response import UpdateAttachmentNatConfigurationResponse
from ..models.update_network_resource_metadata_response import UpdateNetworkResourceMetadataResponse
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def accept_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AcceptAttachmentResponse:
        """Accepts a core network attachment request. Once the attachment request is accepted by a core network owner,
        the attachment is created and connected to a core network.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.accept_attachment(attachment_id, request_options=request_options))

    def create_connect_attachment(
        self,
        *,
        body: ConnectAttachmentsRequest | ConnectAttachmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConnectAttachmentResponse:
        """Creates a core network Connect attachment from a specified core network attachment. A core network Connect
        attachment is a GRE-based tunnel attachment that you can use to establish a connection between a core network
        and an appliance. A core network Connect attachment uses an existing VPC attachment as the underlying transport
        mechanism.

        Args:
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
        return unwrap(self._with_raw_response.create_connect_attachment(body=body, request_options=request_options))

    def create_core_network_prefix_list_association(
        self,
        *,
        body: PrefixListRequest | PrefixListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCoreNetworkPrefixListAssociationResponse:
        """Creates an association between a core network and a prefix list for routing control.

        Args:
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
            self._with_raw_response.create_core_network_prefix_list_association(
                body=body, request_options=request_options
            ),
        )

    def create_site_to_site_vpn_attachment(
        self,
        *,
        body: SiteToSiteVpnAttachmentsRequest | SiteToSiteVpnAttachmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSiteToSiteVpnAttachmentResponse:
        """Creates an Amazon Web Services site-to-site VPN attachment on an edge location of a core network.

        Args:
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
            self._with_raw_response.create_site_to_site_vpn_attachment(body=body, request_options=request_options)
        )

    def create_transit_gateway_peering(
        self,
        *,
        body: TransitGatewayPeeringsRequest | TransitGatewayPeeringsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateTransitGatewayPeeringResponse:
        """Creates a transit gateway peering connection.

        Args:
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
            self._with_raw_response.create_transit_gateway_peering(body=body, request_options=request_options)
        )

    def create_transit_gateway_route_table_attachment(
        self,
        *,
        body: TransitGatewayRouteTableAttachmentsRequest | TransitGatewayRouteTableAttachmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateTransitGatewayRouteTableAttachmentResponse:
        """Creates a transit gateway route table attachment.

        Args:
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
            self._with_raw_response.create_transit_gateway_route_table_attachment(
                body=body, request_options=request_options
            ),
        )

    def delete_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteAttachmentResponse:
        """Deletes an attachment. Supports all attachment types.

        Args:
            attachment_id: The ID of the attachment to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_attachment(attachment_id, request_options=request_options))

    def delete_core_network_policy_version(
        self, core_network_id: str, policy_version_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteCoreNetworkPolicyVersionResponse:
        """Deletes a policy version from a core network. You can't delete the current LIVE policy.

        Args:
            core_network_id: The ID of a core network for the deleted policy.
            policy_version_id: The version ID of the deleted policy.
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
            self._with_raw_response.delete_core_network_policy_version(
                core_network_id, policy_version_id, request_options=request_options
            ),
        )

    def delete_peering(
        self, peering_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeletePeeringResponse:
        """Deletes an existing peering connection.

        Args:
            peering_id: The ID of the peering connection to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_peering(peering_id, request_options=request_options))

    def execute_core_network_change_set(
        self, core_network_id: str, policy_version_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Executes a change set on your core network. Deploys changes globally based on the policy submitted..

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version.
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
            self._with_raw_response.execute_core_network_change_set(
                core_network_id, policy_version_id, request_options=request_options
            ),
        )

    def get_connect_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetConnectAttachmentResponse:
        """Returns information about a core network Connect attachment.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_connect_attachment(attachment_id, request_options=request_options))

    def get_core_network_change_events(
        self,
        core_network_id: str,
        policy_version_id: int,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCoreNetworkChangeEventsResponse:
        """Returns information about a core network change event.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version.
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
            self._with_raw_response.get_core_network_change_events(
                core_network_id,
                policy_version_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def get_core_network_change_set(
        self,
        core_network_id: str,
        policy_version_id: int,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCoreNetworkChangeSetResponse:
        """Returns a change set between the LIVE core network policy and a submitted policy.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version.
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
            self._with_raw_response.get_core_network_change_set(
                core_network_id,
                policy_version_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def get_core_network_policy(
        self,
        core_network_id: str,
        *,
        policy_version_id: int | None = None,
        alias: AliasGetCoreNetworkPolicyOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCoreNetworkPolicyResponse:
        """Returns details about a core network policy. You can get details about your current live policy or any
        previous policy version.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of a core network policy version.
            alias: The alias of a core network policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_core_network_policy(
                core_network_id, policy_version_id=policy_version_id, alias=alias, request_options=request_options
            ),
        )

    def get_network_resource_counts(
        self,
        global_network_id: str,
        *,
        resource_type: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetNetworkResourceCountsResponse:
        """Gets the count of network resources, by resource type, for the specified global network.

        Args:
            global_network_id: The ID of the global network.
            resource_type: The resource type. The following are the supported resource types for Direct Connect: dxcon
                dx-gateway dx-vif The following are the supported resource types for Network Manager: attachment
                connect-peer connection core-network device link peering site The following are the supported resource
                types for Amazon VPC: customer-gateway transit-gateway transit-gateway-attachment
                transit-gateway-connect-peer transit-gateway-route-table vpn-connection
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
            self._with_raw_response.get_network_resource_counts(
                global_network_id,
                resource_type=resource_type,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def get_network_resource_relationships(
        self,
        global_network_id: str,
        *,
        core_network_id: str | None = None,
        registered_gateway_arn: str | None = None,
        aws_region: str | None = None,
        account_id: str | None = None,
        resource_type: str | None = None,
        resource_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetNetworkResourceRelationshipsResponse:
        """Gets the network resource relationships for the specified global network.

        Args:
            global_network_id: The ID of the global network.
            core_network_id: The ID of a core network.
            registered_gateway_arn: The ARN of the registered gateway.
            aws_region: The Amazon Web Services Region.
            account_id: The Amazon Web Services account ID.
            resource_type: The resource type. The following are the supported resource types for Direct Connect: dxcon
                dx-gateway dx-vif The following are the supported resource types for Network Manager: attachment
                connect-peer connection core-network device link peering site The following are the supported resource
                types for Amazon VPC: customer-gateway transit-gateway transit-gateway-attachment
                transit-gateway-connect-peer transit-gateway-route-table vpn-connection
            resource_arn: The ARN of the gateway.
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
            self._with_raw_response.get_network_resource_relationships(
                global_network_id,
                core_network_id=core_network_id,
                registered_gateway_arn=registered_gateway_arn,
                aws_region=aws_region,
                account_id=account_id,
                resource_type=resource_type,
                resource_arn=resource_arn,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def get_network_resources(
        self,
        global_network_id: str,
        *,
        core_network_id: str | None = None,
        registered_gateway_arn: str | None = None,
        aws_region: str | None = None,
        account_id: str | None = None,
        resource_type: str | None = None,
        resource_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetNetworkResourcesResponse:
        """Describes the network resources for the specified global network. The results include information from the
        corresponding Describe call for the resource, minus any sensitive information such as pre-shared keys.

        Args:
            global_network_id: The ID of the global network.
            core_network_id: The ID of a core network.
            registered_gateway_arn: The ARN of the gateway.
            aws_region: The Amazon Web Services Region.
            account_id: The Amazon Web Services account ID.
            resource_type: The resource type. The following are the supported resource types for Direct Connect: dxcon
                dx-gateway dx-vif The following are the supported resource types for Network Manager: attachment
                connect-peer connection core-network device link peering site The following are the supported resource
                types for Amazon VPC: customer-gateway transit-gateway transit-gateway-attachment
                transit-gateway-connect-peer transit-gateway-route-table vpn-connection
            resource_arn: The ARN of the resource.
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
            self._with_raw_response.get_network_resources(
                global_network_id,
                core_network_id=core_network_id,
                registered_gateway_arn=registered_gateway_arn,
                aws_region=aws_region,
                account_id=account_id,
                resource_type=resource_type,
                resource_arn=resource_arn,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def get_network_routes(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksNetworkRoutesRequest | GlobalNetworksNetworkRoutesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetNetworkRoutesResponse:
        """Gets the network routes of the specified global network.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_network_routes(global_network_id, body=body, request_options=request_options)
        )

    def get_network_telemetry(
        self,
        global_network_id: str,
        *,
        core_network_id: str | None = None,
        registered_gateway_arn: str | None = None,
        aws_region: str | None = None,
        account_id: str | None = None,
        resource_type: str | None = None,
        resource_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetNetworkTelemetryResponse:
        """Gets the network telemetry of the specified global network.

        Args:
            global_network_id: The ID of the global network.
            core_network_id: The ID of a core network.
            registered_gateway_arn: The ARN of the gateway.
            aws_region: The Amazon Web Services Region.
            account_id: The Amazon Web Services account ID.
            resource_type: The resource type. The following are the supported resource types: connect-peer
                transit-gateway-connect-peer vpn-connection
            resource_arn: The ARN of the resource.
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
            self._with_raw_response.get_network_telemetry(
                global_network_id,
                core_network_id=core_network_id,
                registered_gateway_arn=registered_gateway_arn,
                aws_region=aws_region,
                account_id=account_id,
                resource_type=resource_type,
                resource_arn=resource_arn,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def get_route_analysis(
        self, global_network_id: str, route_analysis_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetRouteAnalysisResponse:
        """Gets information about the specified route analysis.

        Args:
            global_network_id: The ID of the global network.
            route_analysis_id: The ID of the route analysis.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_route_analysis(
                global_network_id, route_analysis_id, request_options=request_options
            ),
        )

    def get_site_to_site_vpn_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSiteToSiteVpnAttachmentResponse:
        """Returns information about a site-to-site VPN attachment.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_site_to_site_vpn_attachment(attachment_id, request_options=request_options)
        )

    def get_transit_gateway_peering(
        self, peering_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetTransitGatewayPeeringResponse:
        """Returns information about a transit gateway peer.

        Args:
            peering_id: The ID of the peering request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_transit_gateway_peering(peering_id, request_options=request_options))

    def get_transit_gateway_route_table_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetTransitGatewayRouteTableAttachmentResponse:
        """Returns information about a transit gateway route table attachment.

        Args:
            attachment_id: The ID of the transit gateway route table attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_transit_gateway_route_table_attachment(
                attachment_id, request_options=request_options
            ),
        )

    def list_attachment_nat_configurations(
        self,
        *,
        body: NatConfigurationsRequest | NatConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAttachmentNatConfigurationsResponse:
        """Returns the NAT configurations of core network attachments. You must specify either a core network ID or an
        attachment ID. Only the core network owner can list NAT configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_attachment_nat_configurations(body=body, request_options=request_options)
        )

    def list_attachment_routing_policy_associations(
        self,
        core_network_id: str,
        *,
        attachment_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAttachmentRoutingPolicyAssociationsResponse:
        """Lists the routing policy associations for attachments in a core network.

        Args:
            core_network_id: The ID of the core network to list attachment routing policy associations for.
            attachment_id: The ID of a specific attachment to filter the routing policy associations.
            max_results: The maximum number of results to return in a single page.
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
            self._with_raw_response.list_attachment_routing_policy_associations(
                core_network_id,
                attachment_id=attachment_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_attachments(
        self,
        *,
        core_network_id: str | None = None,
        attachment_type: AttachmentTypeListAttachmentsOrStr | None = None,
        edge_location: str | None = None,
        state: StateListAttachmentsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAttachmentsResponse:
        """Returns a list of core network attachments.

        Args:
            core_network_id: The ID of a core network.
            attachment_type: The type of attachment.
            edge_location: The Region where the edge is located.
            state: The state of the attachment.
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
            self._with_raw_response.list_attachments(
                core_network_id=core_network_id,
                attachment_type=attachment_type,
                edge_location=edge_location,
                state=state,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_core_network_policy_versions(
        self,
        core_network_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCoreNetworkPolicyVersionsResponse:
        """Returns a list of core network policy versions.

        Args:
            core_network_id: The ID of a core network.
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
            self._with_raw_response.list_core_network_policy_versions(
                core_network_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_core_network_prefix_list_associations(
        self,
        core_network_id: str,
        *,
        prefix_list_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCoreNetworkPrefixListAssociationsResponse:
        """Lists the prefix list associations for a core network.

        Args:
            core_network_id: The ID of the core network to list prefix list associations for.
            prefix_list_arn: The ARN of a specific prefix list to filter the associations.
            max_results: The maximum number of results to return in a single page.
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
            self._with_raw_response.list_core_network_prefix_list_associations(
                core_network_id,
                prefix_list_arn=prefix_list_arn,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_core_network_routing_information(
        self,
        core_network_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: (
            CoreNetworksCoreNetworkRoutingInformationRequest
            | CoreNetworksCoreNetworkRoutingInformationRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCoreNetworkRoutingInformationResponse:
        """Lists routing information for a core network, including routes and their attributes.

        Args:
            core_network_id: The ID of the core network to retrieve routing information for.
            max_results: The maximum number of routing information entries to return in a single page.
            next_token: The token for the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_core_network_routing_information(
                core_network_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    def list_organization_service_access_status(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListOrganizationServiceAccessStatusResponse:
        """Gets the status of the Service Linked Role (SLR) deployment for the accounts in a given Amazon Web Services
        Organization.

        Args:
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_organization_service_access_status(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_peerings(
        self,
        *,
        core_network_id: str | None = None,
        peering_type: PeeringTypeListPeeringsOrStr | None = None,
        edge_location: str | None = None,
        state: StateListPeeringsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPeeringsResponse:
        """Lists the peerings for a core network.

        Args:
            core_network_id: The ID of a core network.
            peering_type: Returns a list of a peering requests.
            edge_location: Returns a list edge locations for the
            state: Returns a list of the peering request states.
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
            self._with_raw_response.list_peerings(
                core_network_id=core_network_id,
                peering_type=peering_type,
                edge_location=edge_location,
                state=state,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def put_attachment_routing_policy_label(
        self,
        *,
        body: RoutingPolicyLabelRequest | RoutingPolicyLabelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutAttachmentRoutingPolicyLabelResponse:
        """Applies a routing policy label to an attachment for traffic routing decisions.

        Args:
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
            self._with_raw_response.put_attachment_routing_policy_label(body=body, request_options=request_options)
        )

    def put_core_network_policy(
        self,
        core_network_id: str,
        *,
        body: CoreNetworksCoreNetworkPolicyRequest | CoreNetworksCoreNetworkPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutCoreNetworkPolicyResponse:
        """Creates a new, immutable version of a core network policy. A subsequent change set is created showing the
        differences between the LIVE policy and the submitted policy.

        Args:
            core_network_id: The ID of a core network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException CoreNetworkPolicyException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``CoreNetworkPolicyException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.put_core_network_policy(core_network_id, body=body, request_options=request_options)
        )

    def reject_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> RejectAttachmentResponse:
        """Rejects a core network attachment request.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.reject_attachment(attachment_id, request_options=request_options))

    def remove_attachment_routing_policy_label(
        self, core_network_id: str, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> RemoveAttachmentRoutingPolicyLabelResponse:
        """Removes a routing policy label from an attachment.

        Args:
            core_network_id: The ID of the core network containing the attachment.
            attachment_id: The ID of the attachment to remove the routing policy label from.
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
            self._with_raw_response.remove_attachment_routing_policy_label(
                core_network_id, attachment_id, request_options=request_options
            ),
        )

    def restore_core_network_policy_version(
        self, core_network_id: str, policy_version_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> RestoreCoreNetworkPolicyVersionResponse:
        """Restores a previous policy version as a new, immutable version of a core network policy. A subsequent change
        set is created showing the differences between the LIVE policy and restored policy.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version to restore.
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
            self._with_raw_response.restore_core_network_policy_version(
                core_network_id, policy_version_id, request_options=request_options
            ),
        )

    def start_organization_service_access_update(
        self,
        *,
        body: OrganizationsServiceAccessRequest | OrganizationsServiceAccessRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartOrganizationServiceAccessUpdateResponse:
        """Enables the Network Manager service for an Amazon Web Services Organization. This can only be called by a
        management account within the organization.

        Args:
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
            self._with_raw_response.start_organization_service_access_update(body=body, request_options=request_options)
        )

    def start_route_analysis(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksRouteAnalysesRequest | GlobalNetworksRouteAnalysesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartRouteAnalysisResponse:
        """Starts analyzing the routing path between the specified source and destination. For more information, see
        Route Analyzer.

        Args:
            global_network_id: The ID of the global network.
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
            self._with_raw_response.start_route_analysis(global_network_id, body=body, request_options=request_options)
        )

    def update_attachment_nat_configuration(
        self,
        attachment_id: str,
        *,
        body: AttachmentsNatConfigurationRequest | AttachmentsNatConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAttachmentNatConfigurationResponse:
        """Updates the NAT configuration of a core network attachment. You can enable or disable NAT gateway support,
        specify whether the core network installs system routes for the NAT CIDR blocks, and replace the NAT rules of
        the attachment. Specify at least one of NatGatewaySupport, NatSystemRouteSupport, or NatGatewayRules. Only the
        core network owner can update the NAT configuration of an attachment. The attachment must be in the AVAILABLE,
        PENDING_ATTACHMENT_ACCEPTANCE, or PENDING_TAG_ACCEPTANCE state. Changes are applied asynchronously, and the
        attachment is in the UPDATING state while they are applied. If the attachment is pending acceptance, the NAT
        configuration is stored and is applied after the attachment is accepted.

        Args:
            attachment_id: The ID of the attachment to update the NAT configuration for.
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
            self._with_raw_response.update_attachment_nat_configuration(
                attachment_id, body=body, request_options=request_options
            ),
        )

    def update_network_resource_metadata(
        self,
        global_network_id: str,
        resource_arn: str,
        *,
        body: (
            GlobalNetworksNetworkResourcesMetadataRequest | GlobalNetworksNetworkResourcesMetadataRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateNetworkResourceMetadataResponse:
        """Updates the resource metadata for the specified global network.

        Args:
            global_network_id: The ID of the global network.
            resource_arn: The ARN of the resource.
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
            self._with_raw_response.update_network_resource_metadata(
                global_network_id, resource_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def accept_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AcceptAttachmentResponse:
        """Accepts a core network attachment request. Once the attachment request is accepted by a core network owner,
        the attachment is created and connected to a core network.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.accept_attachment(attachment_id, request_options=request_options))

    async def create_connect_attachment(
        self,
        *,
        body: ConnectAttachmentsRequest | ConnectAttachmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConnectAttachmentResponse:
        """Creates a core network Connect attachment from a specified core network attachment. A core network Connect
        attachment is a GRE-based tunnel attachment that you can use to establish a connection between a core network
        and an appliance. A core network Connect attachment uses an existing VPC attachment as the underlying transport
        mechanism.

        Args:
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
            await self._with_raw_response.create_connect_attachment(body=body, request_options=request_options)
        )

    async def create_core_network_prefix_list_association(
        self,
        *,
        body: PrefixListRequest | PrefixListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCoreNetworkPrefixListAssociationResponse:
        """Creates an association between a core network and a prefix list for routing control.

        Args:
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
            await self._with_raw_response.create_core_network_prefix_list_association(
                body=body, request_options=request_options
            ),
        )

    async def create_site_to_site_vpn_attachment(
        self,
        *,
        body: SiteToSiteVpnAttachmentsRequest | SiteToSiteVpnAttachmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSiteToSiteVpnAttachmentResponse:
        """Creates an Amazon Web Services site-to-site VPN attachment on an edge location of a core network.

        Args:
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
            await self._with_raw_response.create_site_to_site_vpn_attachment(body=body, request_options=request_options)
        )

    async def create_transit_gateway_peering(
        self,
        *,
        body: TransitGatewayPeeringsRequest | TransitGatewayPeeringsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateTransitGatewayPeeringResponse:
        """Creates a transit gateway peering connection.

        Args:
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
            await self._with_raw_response.create_transit_gateway_peering(body=body, request_options=request_options)
        )

    async def create_transit_gateway_route_table_attachment(
        self,
        *,
        body: TransitGatewayRouteTableAttachmentsRequest | TransitGatewayRouteTableAttachmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateTransitGatewayRouteTableAttachmentResponse:
        """Creates a transit gateway route table attachment.

        Args:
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
            await self._with_raw_response.create_transit_gateway_route_table_attachment(
                body=body, request_options=request_options
            ),
        )

    async def delete_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteAttachmentResponse:
        """Deletes an attachment. Supports all attachment types.

        Args:
            attachment_id: The ID of the attachment to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_attachment(attachment_id, request_options=request_options))

    async def delete_core_network_policy_version(
        self, core_network_id: str, policy_version_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteCoreNetworkPolicyVersionResponse:
        """Deletes a policy version from a core network. You can't delete the current LIVE policy.

        Args:
            core_network_id: The ID of a core network for the deleted policy.
            policy_version_id: The version ID of the deleted policy.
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
            await self._with_raw_response.delete_core_network_policy_version(
                core_network_id, policy_version_id, request_options=request_options
            ),
        )

    async def delete_peering(
        self, peering_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeletePeeringResponse:
        """Deletes an existing peering connection.

        Args:
            peering_id: The ID of the peering connection to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_peering(peering_id, request_options=request_options))

    async def execute_core_network_change_set(
        self, core_network_id: str, policy_version_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Executes a change set on your core network. Deploys changes globally based on the policy submitted..

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version.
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
            await self._with_raw_response.execute_core_network_change_set(
                core_network_id, policy_version_id, request_options=request_options
            ),
        )

    async def get_connect_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetConnectAttachmentResponse:
        """Returns information about a core network Connect attachment.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_connect_attachment(attachment_id, request_options=request_options)
        )

    async def get_core_network_change_events(
        self,
        core_network_id: str,
        policy_version_id: int,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCoreNetworkChangeEventsResponse:
        """Returns information about a core network change event.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version.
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
            await self._with_raw_response.get_core_network_change_events(
                core_network_id,
                policy_version_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def get_core_network_change_set(
        self,
        core_network_id: str,
        policy_version_id: int,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCoreNetworkChangeSetResponse:
        """Returns a change set between the LIVE core network policy and a submitted policy.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version.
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
            await self._with_raw_response.get_core_network_change_set(
                core_network_id,
                policy_version_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def get_core_network_policy(
        self,
        core_network_id: str,
        *,
        policy_version_id: int | None = None,
        alias: AliasGetCoreNetworkPolicyOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCoreNetworkPolicyResponse:
        """Returns details about a core network policy. You can get details about your current live policy or any
        previous policy version.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of a core network policy version.
            alias: The alias of a core network policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_core_network_policy(
                core_network_id, policy_version_id=policy_version_id, alias=alias, request_options=request_options
            ),
        )

    async def get_network_resource_counts(
        self,
        global_network_id: str,
        *,
        resource_type: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetNetworkResourceCountsResponse:
        """Gets the count of network resources, by resource type, for the specified global network.

        Args:
            global_network_id: The ID of the global network.
            resource_type: The resource type. The following are the supported resource types for Direct Connect: dxcon
                dx-gateway dx-vif The following are the supported resource types for Network Manager: attachment
                connect-peer connection core-network device link peering site The following are the supported resource
                types for Amazon VPC: customer-gateway transit-gateway transit-gateway-attachment
                transit-gateway-connect-peer transit-gateway-route-table vpn-connection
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
            await self._with_raw_response.get_network_resource_counts(
                global_network_id,
                resource_type=resource_type,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def get_network_resource_relationships(
        self,
        global_network_id: str,
        *,
        core_network_id: str | None = None,
        registered_gateway_arn: str | None = None,
        aws_region: str | None = None,
        account_id: str | None = None,
        resource_type: str | None = None,
        resource_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetNetworkResourceRelationshipsResponse:
        """Gets the network resource relationships for the specified global network.

        Args:
            global_network_id: The ID of the global network.
            core_network_id: The ID of a core network.
            registered_gateway_arn: The ARN of the registered gateway.
            aws_region: The Amazon Web Services Region.
            account_id: The Amazon Web Services account ID.
            resource_type: The resource type. The following are the supported resource types for Direct Connect: dxcon
                dx-gateway dx-vif The following are the supported resource types for Network Manager: attachment
                connect-peer connection core-network device link peering site The following are the supported resource
                types for Amazon VPC: customer-gateway transit-gateway transit-gateway-attachment
                transit-gateway-connect-peer transit-gateway-route-table vpn-connection
            resource_arn: The ARN of the gateway.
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
            await self._with_raw_response.get_network_resource_relationships(
                global_network_id,
                core_network_id=core_network_id,
                registered_gateway_arn=registered_gateway_arn,
                aws_region=aws_region,
                account_id=account_id,
                resource_type=resource_type,
                resource_arn=resource_arn,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def get_network_resources(
        self,
        global_network_id: str,
        *,
        core_network_id: str | None = None,
        registered_gateway_arn: str | None = None,
        aws_region: str | None = None,
        account_id: str | None = None,
        resource_type: str | None = None,
        resource_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetNetworkResourcesResponse:
        """Describes the network resources for the specified global network. The results include information from the
        corresponding Describe call for the resource, minus any sensitive information such as pre-shared keys.

        Args:
            global_network_id: The ID of the global network.
            core_network_id: The ID of a core network.
            registered_gateway_arn: The ARN of the gateway.
            aws_region: The Amazon Web Services Region.
            account_id: The Amazon Web Services account ID.
            resource_type: The resource type. The following are the supported resource types for Direct Connect: dxcon
                dx-gateway dx-vif The following are the supported resource types for Network Manager: attachment
                connect-peer connection core-network device link peering site The following are the supported resource
                types for Amazon VPC: customer-gateway transit-gateway transit-gateway-attachment
                transit-gateway-connect-peer transit-gateway-route-table vpn-connection
            resource_arn: The ARN of the resource.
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
            await self._with_raw_response.get_network_resources(
                global_network_id,
                core_network_id=core_network_id,
                registered_gateway_arn=registered_gateway_arn,
                aws_region=aws_region,
                account_id=account_id,
                resource_type=resource_type,
                resource_arn=resource_arn,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def get_network_routes(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksNetworkRoutesRequest | GlobalNetworksNetworkRoutesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetNetworkRoutesResponse:
        """Gets the network routes of the specified global network.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_network_routes(
                global_network_id, body=body, request_options=request_options
            ),
        )

    async def get_network_telemetry(
        self,
        global_network_id: str,
        *,
        core_network_id: str | None = None,
        registered_gateway_arn: str | None = None,
        aws_region: str | None = None,
        account_id: str | None = None,
        resource_type: str | None = None,
        resource_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetNetworkTelemetryResponse:
        """Gets the network telemetry of the specified global network.

        Args:
            global_network_id: The ID of the global network.
            core_network_id: The ID of a core network.
            registered_gateway_arn: The ARN of the gateway.
            aws_region: The Amazon Web Services Region.
            account_id: The Amazon Web Services account ID.
            resource_type: The resource type. The following are the supported resource types: connect-peer
                transit-gateway-connect-peer vpn-connection
            resource_arn: The ARN of the resource.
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
            await self._with_raw_response.get_network_telemetry(
                global_network_id,
                core_network_id=core_network_id,
                registered_gateway_arn=registered_gateway_arn,
                aws_region=aws_region,
                account_id=account_id,
                resource_type=resource_type,
                resource_arn=resource_arn,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def get_route_analysis(
        self,
        global_network_id: str,
        route_analysis_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRouteAnalysisResponse:
        """Gets information about the specified route analysis.

        Args:
            global_network_id: The ID of the global network.
            route_analysis_id: The ID of the route analysis.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_route_analysis(
                global_network_id, route_analysis_id, request_options=request_options
            ),
        )

    async def get_site_to_site_vpn_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSiteToSiteVpnAttachmentResponse:
        """Returns information about a site-to-site VPN attachment.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_site_to_site_vpn_attachment(
                attachment_id, request_options=request_options
            ),
        )

    async def get_transit_gateway_peering(
        self, peering_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetTransitGatewayPeeringResponse:
        """Returns information about a transit gateway peer.

        Args:
            peering_id: The ID of the peering request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_transit_gateway_peering(peering_id, request_options=request_options)
        )

    async def get_transit_gateway_route_table_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetTransitGatewayRouteTableAttachmentResponse:
        """Returns information about a transit gateway route table attachment.

        Args:
            attachment_id: The ID of the transit gateway route table attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_transit_gateway_route_table_attachment(
                attachment_id, request_options=request_options
            ),
        )

    async def list_attachment_nat_configurations(
        self,
        *,
        body: NatConfigurationsRequest | NatConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAttachmentNatConfigurationsResponse:
        """Returns the NAT configurations of core network attachments. You must specify either a core network ID or an
        attachment ID. Only the core network owner can list NAT configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_attachment_nat_configurations(body=body, request_options=request_options)
        )

    async def list_attachment_routing_policy_associations(
        self,
        core_network_id: str,
        *,
        attachment_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAttachmentRoutingPolicyAssociationsResponse:
        """Lists the routing policy associations for attachments in a core network.

        Args:
            core_network_id: The ID of the core network to list attachment routing policy associations for.
            attachment_id: The ID of a specific attachment to filter the routing policy associations.
            max_results: The maximum number of results to return in a single page.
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
            await self._with_raw_response.list_attachment_routing_policy_associations(
                core_network_id,
                attachment_id=attachment_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_attachments(
        self,
        *,
        core_network_id: str | None = None,
        attachment_type: AttachmentTypeListAttachmentsOrStr | None = None,
        edge_location: str | None = None,
        state: StateListAttachmentsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAttachmentsResponse:
        """Returns a list of core network attachments.

        Args:
            core_network_id: The ID of a core network.
            attachment_type: The type of attachment.
            edge_location: The Region where the edge is located.
            state: The state of the attachment.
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
            await self._with_raw_response.list_attachments(
                core_network_id=core_network_id,
                attachment_type=attachment_type,
                edge_location=edge_location,
                state=state,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_core_network_policy_versions(
        self,
        core_network_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCoreNetworkPolicyVersionsResponse:
        """Returns a list of core network policy versions.

        Args:
            core_network_id: The ID of a core network.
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
            await self._with_raw_response.list_core_network_policy_versions(
                core_network_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_core_network_prefix_list_associations(
        self,
        core_network_id: str,
        *,
        prefix_list_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCoreNetworkPrefixListAssociationsResponse:
        """Lists the prefix list associations for a core network.

        Args:
            core_network_id: The ID of the core network to list prefix list associations for.
            prefix_list_arn: The ARN of a specific prefix list to filter the associations.
            max_results: The maximum number of results to return in a single page.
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
            await self._with_raw_response.list_core_network_prefix_list_associations(
                core_network_id,
                prefix_list_arn=prefix_list_arn,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_core_network_routing_information(
        self,
        core_network_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: (
            CoreNetworksCoreNetworkRoutingInformationRequest
            | CoreNetworksCoreNetworkRoutingInformationRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCoreNetworkRoutingInformationResponse:
        """Lists routing information for a core network, including routes and their attributes.

        Args:
            core_network_id: The ID of the core network to retrieve routing information for.
            max_results: The maximum number of routing information entries to return in a single page.
            next_token: The token for the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_core_network_routing_information(
                core_network_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_organization_service_access_status(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListOrganizationServiceAccessStatusResponse:
        """Gets the status of the Service Linked Role (SLR) deployment for the accounts in a given Amazon Web Services
        Organization.

        Args:
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_organization_service_access_status(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_peerings(
        self,
        *,
        core_network_id: str | None = None,
        peering_type: PeeringTypeListPeeringsOrStr | None = None,
        edge_location: str | None = None,
        state: StateListPeeringsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPeeringsResponse:
        """Lists the peerings for a core network.

        Args:
            core_network_id: The ID of a core network.
            peering_type: Returns a list of a peering requests.
            edge_location: Returns a list edge locations for the
            state: Returns a list of the peering request states.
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
            await self._with_raw_response.list_peerings(
                core_network_id=core_network_id,
                peering_type=peering_type,
                edge_location=edge_location,
                state=state,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def put_attachment_routing_policy_label(
        self,
        *,
        body: RoutingPolicyLabelRequest | RoutingPolicyLabelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutAttachmentRoutingPolicyLabelResponse:
        """Applies a routing policy label to an attachment for traffic routing decisions.

        Args:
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
            await self._with_raw_response.put_attachment_routing_policy_label(
                body=body, request_options=request_options
            ),
        )

    async def put_core_network_policy(
        self,
        core_network_id: str,
        *,
        body: CoreNetworksCoreNetworkPolicyRequest | CoreNetworksCoreNetworkPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutCoreNetworkPolicyResponse:
        """Creates a new, immutable version of a core network policy. A subsequent change set is created showing the
        differences between the LIVE policy and the submitted policy.

        Args:
            core_network_id: The ID of a core network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException CoreNetworkPolicyException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``CoreNetworkPolicyException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_core_network_policy(
                core_network_id, body=body, request_options=request_options
            ),
        )

    async def reject_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RejectAttachmentResponse:
        """Rejects a core network attachment request.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.reject_attachment(attachment_id, request_options=request_options))

    async def remove_attachment_routing_policy_label(
        self, core_network_id: str, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RemoveAttachmentRoutingPolicyLabelResponse:
        """Removes a routing policy label from an attachment.

        Args:
            core_network_id: The ID of the core network containing the attachment.
            attachment_id: The ID of the attachment to remove the routing policy label from.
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
            await self._with_raw_response.remove_attachment_routing_policy_label(
                core_network_id, attachment_id, request_options=request_options
            ),
        )

    async def restore_core_network_policy_version(
        self, core_network_id: str, policy_version_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RestoreCoreNetworkPolicyVersionResponse:
        """Restores a previous policy version as a new, immutable version of a core network policy. A subsequent change
        set is created showing the differences between the LIVE policy and restored policy.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version to restore.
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
            await self._with_raw_response.restore_core_network_policy_version(
                core_network_id, policy_version_id, request_options=request_options
            ),
        )

    async def start_organization_service_access_update(
        self,
        *,
        body: OrganizationsServiceAccessRequest | OrganizationsServiceAccessRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartOrganizationServiceAccessUpdateResponse:
        """Enables the Network Manager service for an Amazon Web Services Organization. This can only be called by a
        management account within the organization.

        Args:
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
            await self._with_raw_response.start_organization_service_access_update(
                body=body, request_options=request_options
            ),
        )

    async def start_route_analysis(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksRouteAnalysesRequest | GlobalNetworksRouteAnalysesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartRouteAnalysisResponse:
        """Starts analyzing the routing path between the specified source and destination. For more information, see
        Route Analyzer.

        Args:
            global_network_id: The ID of the global network.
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
            await self._with_raw_response.start_route_analysis(
                global_network_id, body=body, request_options=request_options
            ),
        )

    async def update_attachment_nat_configuration(
        self,
        attachment_id: str,
        *,
        body: AttachmentsNatConfigurationRequest | AttachmentsNatConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAttachmentNatConfigurationResponse:
        """Updates the NAT configuration of a core network attachment. You can enable or disable NAT gateway support,
        specify whether the core network installs system routes for the NAT CIDR blocks, and replace the NAT rules of
        the attachment. Specify at least one of NatGatewaySupport, NatSystemRouteSupport, or NatGatewayRules. Only the
        core network owner can update the NAT configuration of an attachment. The attachment must be in the AVAILABLE,
        PENDING_ATTACHMENT_ACCEPTANCE, or PENDING_TAG_ACCEPTANCE state. Changes are applied asynchronously, and the
        attachment is in the UPDATING state while they are applied. If the attachment is pending acceptance, the NAT
        configuration is stored and is applied after the attachment is accepted.

        Args:
            attachment_id: The ID of the attachment to update the NAT configuration for.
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
            await self._with_raw_response.update_attachment_nat_configuration(
                attachment_id, body=body, request_options=request_options
            ),
        )

    async def update_network_resource_metadata(
        self,
        global_network_id: str,
        resource_arn: str,
        *,
        body: (
            GlobalNetworksNetworkResourcesMetadataRequest | GlobalNetworksNetworkResourcesMetadataRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateNetworkResourceMetadataResponse:
        """Updates the resource metadata for the specified global network.

        Args:
            global_network_id: The ID of the global network.
            resource_arn: The ARN of the resource.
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
            await self._with_raw_response.update_network_resource_metadata(
                global_network_id, resource_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AcceptAttachmentResponse, AcceptAttachmentErrorBody]:
        """Accepts a core network attachment request. Once the attachment request is accepted by a core network owner,
        the attachment is created and connected to a core network.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/attachments/{AttachmentId}/accept"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AcceptAttachmentResponse],
            error_mapper=accept_attachment_error_mapper,
            request_options=request_options,
        )

    def create_connect_attachment(
        self,
        *,
        body: ConnectAttachmentsRequest | ConnectAttachmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectAttachmentResponse, CreateConnectAttachmentErrorBody]:
        """Creates a core network Connect attachment from a specified core network attachment. A core network Connect
        attachment is a GRE-based tunnel attachment that you can use to establish a connection between a core network
        and an appliance. A core network Connect attachment uses an existing VPC attachment as the underlying transport
        mechanism.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connect-attachments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectAttachmentsRequest | ConnectAttachmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConnectAttachmentResponse],
            error_mapper=create_connect_attachment_error_mapper,
            request_options=request_options,
        )

    def create_core_network_prefix_list_association(
        self,
        *,
        body: PrefixListRequest | PrefixListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCoreNetworkPrefixListAssociationResponse, CreateCoreNetworkPrefixListAssociationErrorBody]:
        """Creates an association between a core network and a prefix list for routing control.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/prefix-list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PrefixListRequest | PrefixListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCoreNetworkPrefixListAssociationResponse],
            error_mapper=create_core_network_prefix_list_association_error_mapper,
            request_options=request_options,
        )

    def create_site_to_site_vpn_attachment(
        self,
        *,
        body: SiteToSiteVpnAttachmentsRequest | SiteToSiteVpnAttachmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSiteToSiteVpnAttachmentResponse, CreateSiteToSiteVpnAttachmentErrorBody]:
        """Creates an Amazon Web Services site-to-site VPN attachment on an edge location of a core network.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/site-to-site-vpn-attachments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SiteToSiteVpnAttachmentsRequest | SiteToSiteVpnAttachmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSiteToSiteVpnAttachmentResponse],
            error_mapper=create_site_to_site_vpn_attachment_error_mapper,
            request_options=request_options,
        )

    def create_transit_gateway_peering(
        self,
        *,
        body: TransitGatewayPeeringsRequest | TransitGatewayPeeringsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTransitGatewayPeeringResponse, CreateTransitGatewayPeeringErrorBody]:
        """Creates a transit gateway peering connection.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/transit-gateway-peerings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TransitGatewayPeeringsRequest | TransitGatewayPeeringsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateTransitGatewayPeeringResponse],
            error_mapper=create_transit_gateway_peering_error_mapper,
            request_options=request_options,
        )

    def create_transit_gateway_route_table_attachment(
        self,
        *,
        body: TransitGatewayRouteTableAttachmentsRequest | TransitGatewayRouteTableAttachmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTransitGatewayRouteTableAttachmentResponse, CreateTransitGatewayRouteTableAttachmentErrorBody]:
        """Creates a transit gateway route table attachment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/transit-gateway-route-table-attachments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                TransitGatewayRouteTableAttachmentsRequest | TransitGatewayRouteTableAttachmentsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateTransitGatewayRouteTableAttachmentResponse],
            error_mapper=create_transit_gateway_route_table_attachment_error_mapper,
            request_options=request_options,
        )

    def delete_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteAttachmentResponse, DeleteAttachmentErrorBody]:
        """Deletes an attachment. Supports all attachment types.

        Args:
            attachment_id: The ID of the attachment to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteAttachmentResponse],
            error_mapper=delete_attachment_error_mapper,
            request_options=request_options,
        )

    def delete_core_network_policy_version(
        self, core_network_id: str, policy_version_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteCoreNetworkPolicyVersionResponse, DeleteCoreNetworkPolicyVersionErrorBody]:
        """Deletes a policy version from a core network. You can't delete the current LIVE policy.

        Args:
            core_network_id: The ID of a core network for the deleted policy.
            policy_version_id: The version ID of the deleted policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/core-networks/{CoreNetworkId}/core-network-policy-versions/{PolicyVersionId}"
            ),
            path_params=[
                param[str]("CoreNetworkId", core_network_id),
                param[int]("PolicyVersionId", policy_version_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteCoreNetworkPolicyVersionResponse],
            error_mapper=delete_core_network_policy_version_error_mapper,
            request_options=request_options,
        )

    def delete_peering(
        self, peering_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePeeringResponse, DeletePeeringErrorBody]:
        """Deletes an existing peering connection.

        Args:
            peering_id: The ID of the peering connection to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/peerings/{PeeringId}"),
            path_params=[param[str]("PeeringId", peering_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePeeringResponse],
            error_mapper=delete_peering_error_mapper,
            request_options=request_options,
        )

    def execute_core_network_change_set(
        self, core_network_id: str, policy_version_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ExecuteCoreNetworkChangeSetErrorBody]:
        """Executes a change set on your core network. Deploys changes globally based on the policy submitted..

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/core-networks/{CoreNetworkId}/core-network-change-sets/{PolicyVersionId}/execute"
            ),
            path_params=[
                param[str]("CoreNetworkId", core_network_id),
                param[int]("PolicyVersionId", policy_version_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=execute_core_network_change_set_error_mapper,
            request_options=request_options,
        )

    def get_connect_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetConnectAttachmentResponse, GetConnectAttachmentErrorBody]:
        """Returns information about a core network Connect attachment.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connect-attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConnectAttachmentResponse],
            error_mapper=get_connect_attachment_error_mapper,
            request_options=request_options,
        )

    def get_core_network_change_events(
        self,
        core_network_id: str,
        policy_version_id: int,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCoreNetworkChangeEventsResponse, GetCoreNetworkChangeEventsErrorBody]:
        """Returns information about a core network change event.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/core-networks/{CoreNetworkId}/core-network-change-events/{PolicyVersionId}"
            ),
            path_params=[
                param[str]("CoreNetworkId", core_network_id),
                param[int]("PolicyVersionId", policy_version_id),
            ],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCoreNetworkChangeEventsResponse],
            error_mapper=get_core_network_change_events_error_mapper,
            request_options=request_options,
        )

    def get_core_network_change_set(
        self,
        core_network_id: str,
        policy_version_id: int,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCoreNetworkChangeSetResponse, GetCoreNetworkChangeSetErrorBody]:
        """Returns a change set between the LIVE core network policy and a submitted policy.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/core-networks/{CoreNetworkId}/core-network-change-sets/{PolicyVersionId}"
            ),
            path_params=[
                param[str]("CoreNetworkId", core_network_id),
                param[int]("PolicyVersionId", policy_version_id),
            ],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCoreNetworkChangeSetResponse],
            error_mapper=get_core_network_change_set_error_mapper,
            request_options=request_options,
        )

    def get_core_network_policy(
        self,
        core_network_id: str,
        *,
        policy_version_id: int | None = None,
        alias: AliasGetCoreNetworkPolicyOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCoreNetworkPolicyResponse, GetCoreNetworkPolicyErrorBody]:
        """Returns details about a core network policy. You can get details about your current live policy or any
        previous policy version.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of a core network policy version.
            alias: The alias of a core network policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/core-networks/{CoreNetworkId}/core-network-policy"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            query_params=[
                param[int | None]("policyVersionId", policy_version_id),
                param[AliasGetCoreNetworkPolicyOrStr | None]("alias", alias),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCoreNetworkPolicyResponse],
            error_mapper=get_core_network_policy_error_mapper,
            request_options=request_options,
        )

    def get_network_resource_counts(
        self,
        global_network_id: str,
        *,
        resource_type: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetNetworkResourceCountsResponse, GetNetworkResourceCountsErrorBody]:
        """Gets the count of network resources, by resource type, for the specified global network.

        Args:
            global_network_id: The ID of the global network.
            resource_type: The resource type. The following are the supported resource types for Direct Connect: dxcon
                dx-gateway dx-vif The following are the supported resource types for Network Manager: attachment
                connect-peer connection core-network device link peering site The following are the supported resource
                types for Amazon VPC: customer-gateway transit-gateway transit-gateway-attachment
                transit-gateway-connect-peer transit-gateway-route-table vpn-connection
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/network-resource-count"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[str | None]("resourceType", resource_type),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetNetworkResourceCountsResponse],
            error_mapper=get_network_resource_counts_error_mapper,
            request_options=request_options,
        )

    def get_network_resource_relationships(
        self,
        global_network_id: str,
        *,
        core_network_id: str | None = None,
        registered_gateway_arn: str | None = None,
        aws_region: str | None = None,
        account_id: str | None = None,
        resource_type: str | None = None,
        resource_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetNetworkResourceRelationshipsResponse, GetNetworkResourceRelationshipsErrorBody]:
        """Gets the network resource relationships for the specified global network.

        Args:
            global_network_id: The ID of the global network.
            core_network_id: The ID of a core network.
            registered_gateway_arn: The ARN of the registered gateway.
            aws_region: The Amazon Web Services Region.
            account_id: The Amazon Web Services account ID.
            resource_type: The resource type. The following are the supported resource types for Direct Connect: dxcon
                dx-gateway dx-vif The following are the supported resource types for Network Manager: attachment
                connect-peer connection core-network device link peering site The following are the supported resource
                types for Amazon VPC: customer-gateway transit-gateway transit-gateway-attachment
                transit-gateway-connect-peer transit-gateway-route-table vpn-connection
            resource_arn: The ARN of the gateway.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/network-resource-relationships"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[str | None]("coreNetworkId", core_network_id),
                param[str | None]("registeredGatewayArn", registered_gateway_arn),
                param[str | None]("awsRegion", aws_region),
                param[str | None]("accountId", account_id),
                param[str | None]("resourceType", resource_type),
                param[str | None]("resourceArn", resource_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetNetworkResourceRelationshipsResponse],
            error_mapper=get_network_resource_relationships_error_mapper,
            request_options=request_options,
        )

    def get_network_resources(
        self,
        global_network_id: str,
        *,
        core_network_id: str | None = None,
        registered_gateway_arn: str | None = None,
        aws_region: str | None = None,
        account_id: str | None = None,
        resource_type: str | None = None,
        resource_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetNetworkResourcesResponse, GetNetworkResourcesErrorBody]:
        """Describes the network resources for the specified global network. The results include information from the
        corresponding Describe call for the resource, minus any sensitive information such as pre-shared keys.

        Args:
            global_network_id: The ID of the global network.
            core_network_id: The ID of a core network.
            registered_gateway_arn: The ARN of the gateway.
            aws_region: The Amazon Web Services Region.
            account_id: The Amazon Web Services account ID.
            resource_type: The resource type. The following are the supported resource types for Direct Connect: dxcon
                dx-gateway dx-vif The following are the supported resource types for Network Manager: attachment
                connect-peer connection core-network device link peering site The following are the supported resource
                types for Amazon VPC: customer-gateway transit-gateway transit-gateway-attachment
                transit-gateway-connect-peer transit-gateway-route-table vpn-connection
            resource_arn: The ARN of the resource.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/network-resources"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[str | None]("coreNetworkId", core_network_id),
                param[str | None]("registeredGatewayArn", registered_gateway_arn),
                param[str | None]("awsRegion", aws_region),
                param[str | None]("accountId", account_id),
                param[str | None]("resourceType", resource_type),
                param[str | None]("resourceArn", resource_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetNetworkResourcesResponse],
            error_mapper=get_network_resources_error_mapper,
            request_options=request_options,
        )

    def get_network_routes(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksNetworkRoutesRequest | GlobalNetworksNetworkRoutesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetNetworkRoutesResponse, GetNetworkRoutesErrorBody]:
        """Gets the network routes of the specified global network.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/network-routes"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksNetworkRoutesRequest | GlobalNetworksNetworkRoutesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetNetworkRoutesResponse],
            error_mapper=get_network_routes_error_mapper,
            request_options=request_options,
        )

    def get_network_telemetry(
        self,
        global_network_id: str,
        *,
        core_network_id: str | None = None,
        registered_gateway_arn: str | None = None,
        aws_region: str | None = None,
        account_id: str | None = None,
        resource_type: str | None = None,
        resource_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetNetworkTelemetryResponse, GetNetworkTelemetryErrorBody]:
        """Gets the network telemetry of the specified global network.

        Args:
            global_network_id: The ID of the global network.
            core_network_id: The ID of a core network.
            registered_gateway_arn: The ARN of the gateway.
            aws_region: The Amazon Web Services Region.
            account_id: The Amazon Web Services account ID.
            resource_type: The resource type. The following are the supported resource types: connect-peer
                transit-gateway-connect-peer vpn-connection
            resource_arn: The ARN of the resource.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/network-telemetry"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[str | None]("coreNetworkId", core_network_id),
                param[str | None]("registeredGatewayArn", registered_gateway_arn),
                param[str | None]("awsRegion", aws_region),
                param[str | None]("accountId", account_id),
                param[str | None]("resourceType", resource_type),
                param[str | None]("resourceArn", resource_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetNetworkTelemetryResponse],
            error_mapper=get_network_telemetry_error_mapper,
            request_options=request_options,
        )

    def get_route_analysis(
        self, global_network_id: str, route_analysis_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRouteAnalysisResponse, GetRouteAnalysisErrorBody]:
        """Gets information about the specified route analysis.

        Args:
            global_network_id: The ID of the global network.
            route_analysis_id: The ID of the route analysis.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/route-analyses/{RouteAnalysisId}"),
            path_params=[
                param[str]("GlobalNetworkId", global_network_id),
                param[str]("RouteAnalysisId", route_analysis_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRouteAnalysisResponse],
            error_mapper=get_route_analysis_error_mapper,
            request_options=request_options,
        )

    def get_site_to_site_vpn_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSiteToSiteVpnAttachmentResponse, GetSiteToSiteVpnAttachmentErrorBody]:
        """Returns information about a site-to-site VPN attachment.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/site-to-site-vpn-attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSiteToSiteVpnAttachmentResponse],
            error_mapper=get_site_to_site_vpn_attachment_error_mapper,
            request_options=request_options,
        )

    def get_transit_gateway_peering(
        self, peering_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetTransitGatewayPeeringResponse, GetTransitGatewayPeeringErrorBody]:
        """Returns information about a transit gateway peer.

        Args:
            peering_id: The ID of the peering request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/transit-gateway-peerings/{PeeringId}"),
            path_params=[param[str]("PeeringId", peering_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTransitGatewayPeeringResponse],
            error_mapper=get_transit_gateway_peering_error_mapper,
            request_options=request_options,
        )

    def get_transit_gateway_route_table_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetTransitGatewayRouteTableAttachmentResponse, GetTransitGatewayRouteTableAttachmentErrorBody]:
        """Returns information about a transit gateway route table attachment.

        Args:
            attachment_id: The ID of the transit gateway route table attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/transit-gateway-route-table-attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTransitGatewayRouteTableAttachmentResponse],
            error_mapper=get_transit_gateway_route_table_attachment_error_mapper,
            request_options=request_options,
        )

    def list_attachment_nat_configurations(
        self,
        *,
        body: NatConfigurationsRequest | NatConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAttachmentNatConfigurationsResponse, ListAttachmentNatConfigurationsErrorBody]:
        """Returns the NAT configurations of core network attachments. You must specify either a core network ID or an
        attachment ID. Only the core network owner can list NAT configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/nat-configurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[NatConfigurationsRequest | NatConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAttachmentNatConfigurationsResponse],
            error_mapper=list_attachment_nat_configurations_error_mapper,
            request_options=request_options,
        )

    def list_attachment_routing_policy_associations(
        self,
        core_network_id: str,
        *,
        attachment_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAttachmentRoutingPolicyAssociationsResponse, ListAttachmentRoutingPolicyAssociationsErrorBody]:
        """Lists the routing policy associations for attachments in a core network.

        Args:
            core_network_id: The ID of the core network to list attachment routing policy associations for.
            attachment_id: The ID of a specific attachment to filter the routing policy associations.
            max_results: The maximum number of results to return in a single page.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/routing-policy-label/core-network/{CoreNetworkId}"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            query_params=[
                param[str | None]("attachmentId", attachment_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAttachmentRoutingPolicyAssociationsResponse],
            error_mapper=list_attachment_routing_policy_associations_error_mapper,
            request_options=request_options,
        )

    def list_attachments(
        self,
        *,
        core_network_id: str | None = None,
        attachment_type: AttachmentTypeListAttachmentsOrStr | None = None,
        edge_location: str | None = None,
        state: StateListAttachmentsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAttachmentsResponse, ListAttachmentsErrorBody]:
        """Returns a list of core network attachments.

        Args:
            core_network_id: The ID of a core network.
            attachment_type: The type of attachment.
            edge_location: The Region where the edge is located.
            state: The state of the attachment.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/attachments"),
            query_params=[
                param[str | None]("coreNetworkId", core_network_id),
                param[AttachmentTypeListAttachmentsOrStr | None]("attachmentType", attachment_type),
                param[str | None]("edgeLocation", edge_location),
                param[StateListAttachmentsOrStr | None]("state", state),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAttachmentsResponse],
            error_mapper=list_attachments_error_mapper,
            request_options=request_options,
        )

    def list_core_network_policy_versions(
        self,
        core_network_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoreNetworkPolicyVersionsResponse, ListCoreNetworkPolicyVersionsErrorBody]:
        """Returns a list of core network policy versions.

        Args:
            core_network_id: The ID of a core network.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/core-networks/{CoreNetworkId}/core-network-policy-versions"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCoreNetworkPolicyVersionsResponse],
            error_mapper=list_core_network_policy_versions_error_mapper,
            request_options=request_options,
        )

    def list_core_network_prefix_list_associations(
        self,
        core_network_id: str,
        *,
        prefix_list_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoreNetworkPrefixListAssociationsResponse, ListCoreNetworkPrefixListAssociationsErrorBody]:
        """Lists the prefix list associations for a core network.

        Args:
            core_network_id: The ID of the core network to list prefix list associations for.
            prefix_list_arn: The ARN of a specific prefix list to filter the associations.
            max_results: The maximum number of results to return in a single page.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/prefix-list/core-network/{CoreNetworkId}"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            query_params=[
                param[str | None]("prefixListArn", prefix_list_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCoreNetworkPrefixListAssociationsResponse],
            error_mapper=list_core_network_prefix_list_associations_error_mapper,
            request_options=request_options,
        )

    def list_core_network_routing_information(
        self,
        core_network_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: (
            CoreNetworksCoreNetworkRoutingInformationRequest
            | CoreNetworksCoreNetworkRoutingInformationRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoreNetworkRoutingInformationResponse, ListCoreNetworkRoutingInformationErrorBody]:
        """Lists routing information for a core network, including routes and their attributes.

        Args:
            core_network_id: The ID of the core network to retrieve routing information for.
            max_results: The maximum number of routing information entries to return in a single page.
            next_token: The token for the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/core-networks/{CoreNetworkId}/core-network-routing-information"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CoreNetworksCoreNetworkRoutingInformationRequest
                    | CoreNetworksCoreNetworkRoutingInformationRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCoreNetworkRoutingInformationResponse],
            error_mapper=list_core_network_routing_information_error_mapper,
            request_options=request_options,
        )

    def list_organization_service_access_status(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOrganizationServiceAccessStatusResponse, RawError]:
        """Gets the status of the Service Linked Role (SLR) deployment for the accounts in a given Amazon Web Services
        Organization.

        Args:
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/organizations/service-access"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListOrganizationServiceAccessStatusResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_peerings(
        self,
        *,
        core_network_id: str | None = None,
        peering_type: PeeringTypeListPeeringsOrStr | None = None,
        edge_location: str | None = None,
        state: StateListPeeringsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPeeringsResponse, ListPeeringsErrorBody]:
        """Lists the peerings for a core network.

        Args:
            core_network_id: The ID of a core network.
            peering_type: Returns a list of a peering requests.
            edge_location: Returns a list edge locations for the
            state: Returns a list of the peering request states.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/peerings"),
            query_params=[
                param[str | None]("coreNetworkId", core_network_id),
                param[PeeringTypeListPeeringsOrStr | None]("peeringType", peering_type),
                param[str | None]("edgeLocation", edge_location),
                param[StateListPeeringsOrStr | None]("state", state),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPeeringsResponse],
            error_mapper=list_peerings_error_mapper,
            request_options=request_options,
        )

    def put_attachment_routing_policy_label(
        self,
        *,
        body: RoutingPolicyLabelRequest | RoutingPolicyLabelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutAttachmentRoutingPolicyLabelResponse, PutAttachmentRoutingPolicyLabelErrorBody]:
        """Applies a routing policy label to an attachment for traffic routing decisions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/routing-policy-label"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutingPolicyLabelRequest | RoutingPolicyLabelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutAttachmentRoutingPolicyLabelResponse],
            error_mapper=put_attachment_routing_policy_label_error_mapper,
            request_options=request_options,
        )

    def put_core_network_policy(
        self,
        core_network_id: str,
        *,
        body: CoreNetworksCoreNetworkPolicyRequest | CoreNetworksCoreNetworkPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutCoreNetworkPolicyResponse, PutCoreNetworkPolicyErrorBody]:
        """Creates a new, immutable version of a core network policy. A subsequent change set is created showing the
        differences between the LIVE policy and the submitted policy.

        Args:
            core_network_id: The ID of a core network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/core-networks/{CoreNetworkId}/core-network-policy"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CoreNetworksCoreNetworkPolicyRequest | CoreNetworksCoreNetworkPolicyRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutCoreNetworkPolicyResponse],
            error_mapper=put_core_network_policy_error_mapper,
            request_options=request_options,
        )

    def reject_attachment(
        self, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RejectAttachmentResponse, RejectAttachmentErrorBody]:
        """Rejects a core network attachment request.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/attachments/{AttachmentId}/reject"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RejectAttachmentResponse],
            error_mapper=reject_attachment_error_mapper,
            request_options=request_options,
        )

    def remove_attachment_routing_policy_label(
        self, core_network_id: str, attachment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RemoveAttachmentRoutingPolicyLabelResponse, RemoveAttachmentRoutingPolicyLabelErrorBody]:
        """Removes a routing policy label from an attachment.

        Args:
            core_network_id: The ID of the core network containing the attachment.
            attachment_id: The ID of the attachment to remove the routing policy label from.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/routing-policy-label/core-network/{CoreNetworkId}/attachment/{AttachmentId}"
            ),
            path_params=[param[str]("CoreNetworkId", core_network_id), param[str]("AttachmentId", attachment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RemoveAttachmentRoutingPolicyLabelResponse],
            error_mapper=remove_attachment_routing_policy_label_error_mapper,
            request_options=request_options,
        )

    def restore_core_network_policy_version(
        self, core_network_id: str, policy_version_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RestoreCoreNetworkPolicyVersionResponse, RestoreCoreNetworkPolicyVersionErrorBody]:
        """Restores a previous policy version as a new, immutable version of a core network policy. A subsequent change
        set is created showing the differences between the LIVE policy and restored policy.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version to restore.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/core-networks/{CoreNetworkId}/core-network-policy-versions/{PolicyVersionId}/restore"
            ),
            path_params=[
                param[str]("CoreNetworkId", core_network_id),
                param[int]("PolicyVersionId", policy_version_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RestoreCoreNetworkPolicyVersionResponse],
            error_mapper=restore_core_network_policy_version_error_mapper,
            request_options=request_options,
        )

    def start_organization_service_access_update(
        self,
        *,
        body: OrganizationsServiceAccessRequest | OrganizationsServiceAccessRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartOrganizationServiceAccessUpdateResponse, StartOrganizationServiceAccessUpdateErrorBody]:
        """Enables the Network Manager service for an Amazon Web Services Organization. This can only be called by a
        management account within the organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/organizations/service-access"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OrganizationsServiceAccessRequest | OrganizationsServiceAccessRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartOrganizationServiceAccessUpdateResponse],
            error_mapper=start_organization_service_access_update_error_mapper,
            request_options=request_options,
        )

    def start_route_analysis(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksRouteAnalysesRequest | GlobalNetworksRouteAnalysesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartRouteAnalysisResponse, StartRouteAnalysisErrorBody]:
        """Starts analyzing the routing path between the specified source and destination. For more information, see
        Route Analyzer.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/route-analyses"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksRouteAnalysesRequest | GlobalNetworksRouteAnalysesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartRouteAnalysisResponse],
            error_mapper=start_route_analysis_error_mapper,
            request_options=request_options,
        )

    def update_attachment_nat_configuration(
        self,
        attachment_id: str,
        *,
        body: AttachmentsNatConfigurationRequest | AttachmentsNatConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAttachmentNatConfigurationResponse, UpdateAttachmentNatConfigurationErrorBody]:
        """Updates the NAT configuration of a core network attachment. You can enable or disable NAT gateway support,
        specify whether the core network installs system routes for the NAT CIDR blocks, and replace the NAT rules of
        the attachment. Specify at least one of NatGatewaySupport, NatSystemRouteSupport, or NatGatewayRules. Only the
        core network owner can update the NAT configuration of an attachment. The attachment must be in the AVAILABLE,
        PENDING_ATTACHMENT_ACCEPTANCE, or PENDING_TAG_ACCEPTANCE state. Changes are applied asynchronously, and the
        attachment is in the UPDATING state while they are applied. If the attachment is pending acceptance, the NAT
        configuration is stored and is applied after the attachment is accepted.

        Args:
            attachment_id: The ID of the attachment to update the NAT configuration for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/attachments/{AttachmentId}/nat-configuration"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AttachmentsNatConfigurationRequest | AttachmentsNatConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAttachmentNatConfigurationResponse],
            error_mapper=update_attachment_nat_configuration_error_mapper,
            request_options=request_options,
        )

    def update_network_resource_metadata(
        self,
        global_network_id: str,
        resource_arn: str,
        *,
        body: (
            GlobalNetworksNetworkResourcesMetadataRequest | GlobalNetworksNetworkResourcesMetadataRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateNetworkResourceMetadataResponse, UpdateNetworkResourceMetadataErrorBody]:
        """Updates the resource metadata for the specified global network.

        Args:
            global_network_id: The ID of the global network.
            resource_arn: The ARN of the resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/global-networks/{GlobalNetworkId}/network-resources/{ResourceArn}/metadata"
            ),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GlobalNetworksNetworkResourcesMetadataRequest | GlobalNetworksNetworkResourcesMetadataRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateNetworkResourceMetadataResponse],
            error_mapper=update_network_resource_metadata_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AcceptAttachmentResponse, AcceptAttachmentErrorBody]:
        """Accepts a core network attachment request. Once the attachment request is accepted by a core network owner,
        the attachment is created and connected to a core network.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/attachments/{AttachmentId}/accept"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AcceptAttachmentResponse],
            error_mapper=accept_attachment_error_mapper,
            request_options=request_options,
        )

    async def create_connect_attachment(
        self,
        *,
        body: ConnectAttachmentsRequest | ConnectAttachmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectAttachmentResponse, CreateConnectAttachmentErrorBody]:
        """Creates a core network Connect attachment from a specified core network attachment. A core network Connect
        attachment is a GRE-based tunnel attachment that you can use to establish a connection between a core network
        and an appliance. A core network Connect attachment uses an existing VPC attachment as the underlying transport
        mechanism.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connect-attachments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectAttachmentsRequest | ConnectAttachmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConnectAttachmentResponse],
            error_mapper=create_connect_attachment_error_mapper,
            request_options=request_options,
        )

    async def create_core_network_prefix_list_association(
        self,
        *,
        body: PrefixListRequest | PrefixListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCoreNetworkPrefixListAssociationResponse, CreateCoreNetworkPrefixListAssociationErrorBody]:
        """Creates an association between a core network and a prefix list for routing control.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/prefix-list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PrefixListRequest | PrefixListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCoreNetworkPrefixListAssociationResponse],
            error_mapper=create_core_network_prefix_list_association_error_mapper,
            request_options=request_options,
        )

    async def create_site_to_site_vpn_attachment(
        self,
        *,
        body: SiteToSiteVpnAttachmentsRequest | SiteToSiteVpnAttachmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSiteToSiteVpnAttachmentResponse, CreateSiteToSiteVpnAttachmentErrorBody]:
        """Creates an Amazon Web Services site-to-site VPN attachment on an edge location of a core network.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/site-to-site-vpn-attachments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SiteToSiteVpnAttachmentsRequest | SiteToSiteVpnAttachmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSiteToSiteVpnAttachmentResponse],
            error_mapper=create_site_to_site_vpn_attachment_error_mapper,
            request_options=request_options,
        )

    async def create_transit_gateway_peering(
        self,
        *,
        body: TransitGatewayPeeringsRequest | TransitGatewayPeeringsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTransitGatewayPeeringResponse, CreateTransitGatewayPeeringErrorBody]:
        """Creates a transit gateway peering connection.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/transit-gateway-peerings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TransitGatewayPeeringsRequest | TransitGatewayPeeringsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateTransitGatewayPeeringResponse],
            error_mapper=create_transit_gateway_peering_error_mapper,
            request_options=request_options,
        )

    async def create_transit_gateway_route_table_attachment(
        self,
        *,
        body: TransitGatewayRouteTableAttachmentsRequest | TransitGatewayRouteTableAttachmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTransitGatewayRouteTableAttachmentResponse, CreateTransitGatewayRouteTableAttachmentErrorBody]:
        """Creates a transit gateway route table attachment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/transit-gateway-route-table-attachments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                TransitGatewayRouteTableAttachmentsRequest | TransitGatewayRouteTableAttachmentsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateTransitGatewayRouteTableAttachmentResponse],
            error_mapper=create_transit_gateway_route_table_attachment_error_mapper,
            request_options=request_options,
        )

    async def delete_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteAttachmentResponse, DeleteAttachmentErrorBody]:
        """Deletes an attachment. Supports all attachment types.

        Args:
            attachment_id: The ID of the attachment to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteAttachmentResponse],
            error_mapper=delete_attachment_error_mapper,
            request_options=request_options,
        )

    async def delete_core_network_policy_version(
        self, core_network_id: str, policy_version_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteCoreNetworkPolicyVersionResponse, DeleteCoreNetworkPolicyVersionErrorBody]:
        """Deletes a policy version from a core network. You can't delete the current LIVE policy.

        Args:
            core_network_id: The ID of a core network for the deleted policy.
            policy_version_id: The version ID of the deleted policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/core-networks/{CoreNetworkId}/core-network-policy-versions/{PolicyVersionId}"
            ),
            path_params=[
                param[str]("CoreNetworkId", core_network_id),
                param[int]("PolicyVersionId", policy_version_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteCoreNetworkPolicyVersionResponse],
            error_mapper=delete_core_network_policy_version_error_mapper,
            request_options=request_options,
        )

    async def delete_peering(
        self, peering_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePeeringResponse, DeletePeeringErrorBody]:
        """Deletes an existing peering connection.

        Args:
            peering_id: The ID of the peering connection to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/peerings/{PeeringId}"),
            path_params=[param[str]("PeeringId", peering_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePeeringResponse],
            error_mapper=delete_peering_error_mapper,
            request_options=request_options,
        )

    async def execute_core_network_change_set(
        self, core_network_id: str, policy_version_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ExecuteCoreNetworkChangeSetErrorBody]:
        """Executes a change set on your core network. Deploys changes globally based on the policy submitted..

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/core-networks/{CoreNetworkId}/core-network-change-sets/{PolicyVersionId}/execute"
            ),
            path_params=[
                param[str]("CoreNetworkId", core_network_id),
                param[int]("PolicyVersionId", policy_version_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=execute_core_network_change_set_error_mapper,
            request_options=request_options,
        )

    async def get_connect_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetConnectAttachmentResponse, GetConnectAttachmentErrorBody]:
        """Returns information about a core network Connect attachment.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connect-attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConnectAttachmentResponse],
            error_mapper=get_connect_attachment_error_mapper,
            request_options=request_options,
        )

    async def get_core_network_change_events(
        self,
        core_network_id: str,
        policy_version_id: int,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCoreNetworkChangeEventsResponse, GetCoreNetworkChangeEventsErrorBody]:
        """Returns information about a core network change event.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/core-networks/{CoreNetworkId}/core-network-change-events/{PolicyVersionId}"
            ),
            path_params=[
                param[str]("CoreNetworkId", core_network_id),
                param[int]("PolicyVersionId", policy_version_id),
            ],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCoreNetworkChangeEventsResponse],
            error_mapper=get_core_network_change_events_error_mapper,
            request_options=request_options,
        )

    async def get_core_network_change_set(
        self,
        core_network_id: str,
        policy_version_id: int,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCoreNetworkChangeSetResponse, GetCoreNetworkChangeSetErrorBody]:
        """Returns a change set between the LIVE core network policy and a submitted policy.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/core-networks/{CoreNetworkId}/core-network-change-sets/{PolicyVersionId}"
            ),
            path_params=[
                param[str]("CoreNetworkId", core_network_id),
                param[int]("PolicyVersionId", policy_version_id),
            ],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCoreNetworkChangeSetResponse],
            error_mapper=get_core_network_change_set_error_mapper,
            request_options=request_options,
        )

    async def get_core_network_policy(
        self,
        core_network_id: str,
        *,
        policy_version_id: int | None = None,
        alias: AliasGetCoreNetworkPolicyOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCoreNetworkPolicyResponse, GetCoreNetworkPolicyErrorBody]:
        """Returns details about a core network policy. You can get details about your current live policy or any
        previous policy version.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of a core network policy version.
            alias: The alias of a core network policy
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/core-networks/{CoreNetworkId}/core-network-policy"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            query_params=[
                param[int | None]("policyVersionId", policy_version_id),
                param[AliasGetCoreNetworkPolicyOrStr | None]("alias", alias),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCoreNetworkPolicyResponse],
            error_mapper=get_core_network_policy_error_mapper,
            request_options=request_options,
        )

    async def get_network_resource_counts(
        self,
        global_network_id: str,
        *,
        resource_type: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetNetworkResourceCountsResponse, GetNetworkResourceCountsErrorBody]:
        """Gets the count of network resources, by resource type, for the specified global network.

        Args:
            global_network_id: The ID of the global network.
            resource_type: The resource type. The following are the supported resource types for Direct Connect: dxcon
                dx-gateway dx-vif The following are the supported resource types for Network Manager: attachment
                connect-peer connection core-network device link peering site The following are the supported resource
                types for Amazon VPC: customer-gateway transit-gateway transit-gateway-attachment
                transit-gateway-connect-peer transit-gateway-route-table vpn-connection
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/network-resource-count"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[str | None]("resourceType", resource_type),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetNetworkResourceCountsResponse],
            error_mapper=get_network_resource_counts_error_mapper,
            request_options=request_options,
        )

    async def get_network_resource_relationships(
        self,
        global_network_id: str,
        *,
        core_network_id: str | None = None,
        registered_gateway_arn: str | None = None,
        aws_region: str | None = None,
        account_id: str | None = None,
        resource_type: str | None = None,
        resource_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetNetworkResourceRelationshipsResponse, GetNetworkResourceRelationshipsErrorBody]:
        """Gets the network resource relationships for the specified global network.

        Args:
            global_network_id: The ID of the global network.
            core_network_id: The ID of a core network.
            registered_gateway_arn: The ARN of the registered gateway.
            aws_region: The Amazon Web Services Region.
            account_id: The Amazon Web Services account ID.
            resource_type: The resource type. The following are the supported resource types for Direct Connect: dxcon
                dx-gateway dx-vif The following are the supported resource types for Network Manager: attachment
                connect-peer connection core-network device link peering site The following are the supported resource
                types for Amazon VPC: customer-gateway transit-gateway transit-gateway-attachment
                transit-gateway-connect-peer transit-gateway-route-table vpn-connection
            resource_arn: The ARN of the gateway.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/network-resource-relationships"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[str | None]("coreNetworkId", core_network_id),
                param[str | None]("registeredGatewayArn", registered_gateway_arn),
                param[str | None]("awsRegion", aws_region),
                param[str | None]("accountId", account_id),
                param[str | None]("resourceType", resource_type),
                param[str | None]("resourceArn", resource_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetNetworkResourceRelationshipsResponse],
            error_mapper=get_network_resource_relationships_error_mapper,
            request_options=request_options,
        )

    async def get_network_resources(
        self,
        global_network_id: str,
        *,
        core_network_id: str | None = None,
        registered_gateway_arn: str | None = None,
        aws_region: str | None = None,
        account_id: str | None = None,
        resource_type: str | None = None,
        resource_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetNetworkResourcesResponse, GetNetworkResourcesErrorBody]:
        """Describes the network resources for the specified global network. The results include information from the
        corresponding Describe call for the resource, minus any sensitive information such as pre-shared keys.

        Args:
            global_network_id: The ID of the global network.
            core_network_id: The ID of a core network.
            registered_gateway_arn: The ARN of the gateway.
            aws_region: The Amazon Web Services Region.
            account_id: The Amazon Web Services account ID.
            resource_type: The resource type. The following are the supported resource types for Direct Connect: dxcon
                dx-gateway dx-vif The following are the supported resource types for Network Manager: attachment
                connect-peer connection core-network device link peering site The following are the supported resource
                types for Amazon VPC: customer-gateway transit-gateway transit-gateway-attachment
                transit-gateway-connect-peer transit-gateway-route-table vpn-connection
            resource_arn: The ARN of the resource.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/network-resources"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[str | None]("coreNetworkId", core_network_id),
                param[str | None]("registeredGatewayArn", registered_gateway_arn),
                param[str | None]("awsRegion", aws_region),
                param[str | None]("accountId", account_id),
                param[str | None]("resourceType", resource_type),
                param[str | None]("resourceArn", resource_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetNetworkResourcesResponse],
            error_mapper=get_network_resources_error_mapper,
            request_options=request_options,
        )

    async def get_network_routes(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksNetworkRoutesRequest | GlobalNetworksNetworkRoutesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetNetworkRoutesResponse, GetNetworkRoutesErrorBody]:
        """Gets the network routes of the specified global network.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/network-routes"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksNetworkRoutesRequest | GlobalNetworksNetworkRoutesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetNetworkRoutesResponse],
            error_mapper=get_network_routes_error_mapper,
            request_options=request_options,
        )

    async def get_network_telemetry(
        self,
        global_network_id: str,
        *,
        core_network_id: str | None = None,
        registered_gateway_arn: str | None = None,
        aws_region: str | None = None,
        account_id: str | None = None,
        resource_type: str | None = None,
        resource_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetNetworkTelemetryResponse, GetNetworkTelemetryErrorBody]:
        """Gets the network telemetry of the specified global network.

        Args:
            global_network_id: The ID of the global network.
            core_network_id: The ID of a core network.
            registered_gateway_arn: The ARN of the gateway.
            aws_region: The Amazon Web Services Region.
            account_id: The Amazon Web Services account ID.
            resource_type: The resource type. The following are the supported resource types: connect-peer
                transit-gateway-connect-peer vpn-connection
            resource_arn: The ARN of the resource.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/network-telemetry"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            query_params=[
                param[str | None]("coreNetworkId", core_network_id),
                param[str | None]("registeredGatewayArn", registered_gateway_arn),
                param[str | None]("awsRegion", aws_region),
                param[str | None]("accountId", account_id),
                param[str | None]("resourceType", resource_type),
                param[str | None]("resourceArn", resource_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetNetworkTelemetryResponse],
            error_mapper=get_network_telemetry_error_mapper,
            request_options=request_options,
        )

    async def get_route_analysis(
        self,
        global_network_id: str,
        route_analysis_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRouteAnalysisResponse, GetRouteAnalysisErrorBody]:
        """Gets information about the specified route analysis.

        Args:
            global_network_id: The ID of the global network.
            route_analysis_id: The ID of the route analysis.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/route-analyses/{RouteAnalysisId}"),
            path_params=[
                param[str]("GlobalNetworkId", global_network_id),
                param[str]("RouteAnalysisId", route_analysis_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRouteAnalysisResponse],
            error_mapper=get_route_analysis_error_mapper,
            request_options=request_options,
        )

    async def get_site_to_site_vpn_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSiteToSiteVpnAttachmentResponse, GetSiteToSiteVpnAttachmentErrorBody]:
        """Returns information about a site-to-site VPN attachment.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/site-to-site-vpn-attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSiteToSiteVpnAttachmentResponse],
            error_mapper=get_site_to_site_vpn_attachment_error_mapper,
            request_options=request_options,
        )

    async def get_transit_gateway_peering(
        self, peering_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetTransitGatewayPeeringResponse, GetTransitGatewayPeeringErrorBody]:
        """Returns information about a transit gateway peer.

        Args:
            peering_id: The ID of the peering request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/transit-gateway-peerings/{PeeringId}"),
            path_params=[param[str]("PeeringId", peering_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTransitGatewayPeeringResponse],
            error_mapper=get_transit_gateway_peering_error_mapper,
            request_options=request_options,
        )

    async def get_transit_gateway_route_table_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetTransitGatewayRouteTableAttachmentResponse, GetTransitGatewayRouteTableAttachmentErrorBody]:
        """Returns information about a transit gateway route table attachment.

        Args:
            attachment_id: The ID of the transit gateway route table attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/transit-gateway-route-table-attachments/{AttachmentId}"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTransitGatewayRouteTableAttachmentResponse],
            error_mapper=get_transit_gateway_route_table_attachment_error_mapper,
            request_options=request_options,
        )

    async def list_attachment_nat_configurations(
        self,
        *,
        body: NatConfigurationsRequest | NatConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAttachmentNatConfigurationsResponse, ListAttachmentNatConfigurationsErrorBody]:
        """Returns the NAT configurations of core network attachments. You must specify either a core network ID or an
        attachment ID. Only the core network owner can list NAT configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/nat-configurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[NatConfigurationsRequest | NatConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAttachmentNatConfigurationsResponse],
            error_mapper=list_attachment_nat_configurations_error_mapper,
            request_options=request_options,
        )

    async def list_attachment_routing_policy_associations(
        self,
        core_network_id: str,
        *,
        attachment_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAttachmentRoutingPolicyAssociationsResponse, ListAttachmentRoutingPolicyAssociationsErrorBody]:
        """Lists the routing policy associations for attachments in a core network.

        Args:
            core_network_id: The ID of the core network to list attachment routing policy associations for.
            attachment_id: The ID of a specific attachment to filter the routing policy associations.
            max_results: The maximum number of results to return in a single page.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/routing-policy-label/core-network/{CoreNetworkId}"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            query_params=[
                param[str | None]("attachmentId", attachment_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAttachmentRoutingPolicyAssociationsResponse],
            error_mapper=list_attachment_routing_policy_associations_error_mapper,
            request_options=request_options,
        )

    async def list_attachments(
        self,
        *,
        core_network_id: str | None = None,
        attachment_type: AttachmentTypeListAttachmentsOrStr | None = None,
        edge_location: str | None = None,
        state: StateListAttachmentsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAttachmentsResponse, ListAttachmentsErrorBody]:
        """Returns a list of core network attachments.

        Args:
            core_network_id: The ID of a core network.
            attachment_type: The type of attachment.
            edge_location: The Region where the edge is located.
            state: The state of the attachment.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/attachments"),
            query_params=[
                param[str | None]("coreNetworkId", core_network_id),
                param[AttachmentTypeListAttachmentsOrStr | None]("attachmentType", attachment_type),
                param[str | None]("edgeLocation", edge_location),
                param[StateListAttachmentsOrStr | None]("state", state),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAttachmentsResponse],
            error_mapper=list_attachments_error_mapper,
            request_options=request_options,
        )

    async def list_core_network_policy_versions(
        self,
        core_network_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoreNetworkPolicyVersionsResponse, ListCoreNetworkPolicyVersionsErrorBody]:
        """Returns a list of core network policy versions.

        Args:
            core_network_id: The ID of a core network.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/core-networks/{CoreNetworkId}/core-network-policy-versions"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCoreNetworkPolicyVersionsResponse],
            error_mapper=list_core_network_policy_versions_error_mapper,
            request_options=request_options,
        )

    async def list_core_network_prefix_list_associations(
        self,
        core_network_id: str,
        *,
        prefix_list_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoreNetworkPrefixListAssociationsResponse, ListCoreNetworkPrefixListAssociationsErrorBody]:
        """Lists the prefix list associations for a core network.

        Args:
            core_network_id: The ID of the core network to list prefix list associations for.
            prefix_list_arn: The ARN of a specific prefix list to filter the associations.
            max_results: The maximum number of results to return in a single page.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/prefix-list/core-network/{CoreNetworkId}"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            query_params=[
                param[str | None]("prefixListArn", prefix_list_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCoreNetworkPrefixListAssociationsResponse],
            error_mapper=list_core_network_prefix_list_associations_error_mapper,
            request_options=request_options,
        )

    async def list_core_network_routing_information(
        self,
        core_network_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: (
            CoreNetworksCoreNetworkRoutingInformationRequest
            | CoreNetworksCoreNetworkRoutingInformationRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoreNetworkRoutingInformationResponse, ListCoreNetworkRoutingInformationErrorBody]:
        """Lists routing information for a core network, including routes and their attributes.

        Args:
            core_network_id: The ID of the core network to retrieve routing information for.
            max_results: The maximum number of routing information entries to return in a single page.
            next_token: The token for the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/core-networks/{CoreNetworkId}/core-network-routing-information"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CoreNetworksCoreNetworkRoutingInformationRequest
                    | CoreNetworksCoreNetworkRoutingInformationRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCoreNetworkRoutingInformationResponse],
            error_mapper=list_core_network_routing_information_error_mapper,
            request_options=request_options,
        )

    async def list_organization_service_access_status(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOrganizationServiceAccessStatusResponse, RawError]:
        """Gets the status of the Service Linked Role (SLR) deployment for the accounts in a given Amazon Web Services
        Organization.

        Args:
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/organizations/service-access"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListOrganizationServiceAccessStatusResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_peerings(
        self,
        *,
        core_network_id: str | None = None,
        peering_type: PeeringTypeListPeeringsOrStr | None = None,
        edge_location: str | None = None,
        state: StateListPeeringsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPeeringsResponse, ListPeeringsErrorBody]:
        """Lists the peerings for a core network.

        Args:
            core_network_id: The ID of a core network.
            peering_type: Returns a list of a peering requests.
            edge_location: Returns a list edge locations for the
            state: Returns a list of the peering request states.
            max_results: The maximum number of results to return.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/peerings"),
            query_params=[
                param[str | None]("coreNetworkId", core_network_id),
                param[PeeringTypeListPeeringsOrStr | None]("peeringType", peering_type),
                param[str | None]("edgeLocation", edge_location),
                param[StateListPeeringsOrStr | None]("state", state),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPeeringsResponse],
            error_mapper=list_peerings_error_mapper,
            request_options=request_options,
        )

    async def put_attachment_routing_policy_label(
        self,
        *,
        body: RoutingPolicyLabelRequest | RoutingPolicyLabelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutAttachmentRoutingPolicyLabelResponse, PutAttachmentRoutingPolicyLabelErrorBody]:
        """Applies a routing policy label to an attachment for traffic routing decisions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/routing-policy-label"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutingPolicyLabelRequest | RoutingPolicyLabelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutAttachmentRoutingPolicyLabelResponse],
            error_mapper=put_attachment_routing_policy_label_error_mapper,
            request_options=request_options,
        )

    async def put_core_network_policy(
        self,
        core_network_id: str,
        *,
        body: CoreNetworksCoreNetworkPolicyRequest | CoreNetworksCoreNetworkPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutCoreNetworkPolicyResponse, PutCoreNetworkPolicyErrorBody]:
        """Creates a new, immutable version of a core network policy. A subsequent change set is created showing the
        differences between the LIVE policy and the submitted policy.

        Args:
            core_network_id: The ID of a core network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/core-networks/{CoreNetworkId}/core-network-policy"),
            path_params=[param[str]("CoreNetworkId", core_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CoreNetworksCoreNetworkPolicyRequest | CoreNetworksCoreNetworkPolicyRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutCoreNetworkPolicyResponse],
            error_mapper=put_core_network_policy_error_mapper,
            request_options=request_options,
        )

    async def reject_attachment(
        self, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RejectAttachmentResponse, RejectAttachmentErrorBody]:
        """Rejects a core network attachment request.

        Args:
            attachment_id: The ID of the attachment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/attachments/{AttachmentId}/reject"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RejectAttachmentResponse],
            error_mapper=reject_attachment_error_mapper,
            request_options=request_options,
        )

    async def remove_attachment_routing_policy_label(
        self, core_network_id: str, attachment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RemoveAttachmentRoutingPolicyLabelResponse, RemoveAttachmentRoutingPolicyLabelErrorBody]:
        """Removes a routing policy label from an attachment.

        Args:
            core_network_id: The ID of the core network containing the attachment.
            attachment_id: The ID of the attachment to remove the routing policy label from.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/routing-policy-label/core-network/{CoreNetworkId}/attachment/{AttachmentId}"
            ),
            path_params=[param[str]("CoreNetworkId", core_network_id), param[str]("AttachmentId", attachment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RemoveAttachmentRoutingPolicyLabelResponse],
            error_mapper=remove_attachment_routing_policy_label_error_mapper,
            request_options=request_options,
        )

    async def restore_core_network_policy_version(
        self, core_network_id: str, policy_version_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RestoreCoreNetworkPolicyVersionResponse, RestoreCoreNetworkPolicyVersionErrorBody]:
        """Restores a previous policy version as a new, immutable version of a core network policy. A subsequent change
        set is created showing the differences between the LIVE policy and restored policy.

        Args:
            core_network_id: The ID of a core network.
            policy_version_id: The ID of the policy version to restore.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/core-networks/{CoreNetworkId}/core-network-policy-versions/{PolicyVersionId}/restore"
            ),
            path_params=[
                param[str]("CoreNetworkId", core_network_id),
                param[int]("PolicyVersionId", policy_version_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RestoreCoreNetworkPolicyVersionResponse],
            error_mapper=restore_core_network_policy_version_error_mapper,
            request_options=request_options,
        )

    async def start_organization_service_access_update(
        self,
        *,
        body: OrganizationsServiceAccessRequest | OrganizationsServiceAccessRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartOrganizationServiceAccessUpdateResponse, StartOrganizationServiceAccessUpdateErrorBody]:
        """Enables the Network Manager service for an Amazon Web Services Organization. This can only be called by a
        management account within the organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/organizations/service-access"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OrganizationsServiceAccessRequest | OrganizationsServiceAccessRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartOrganizationServiceAccessUpdateResponse],
            error_mapper=start_organization_service_access_update_error_mapper,
            request_options=request_options,
        )

    async def start_route_analysis(
        self,
        global_network_id: str,
        *,
        body: GlobalNetworksRouteAnalysesRequest | GlobalNetworksRouteAnalysesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartRouteAnalysisResponse, StartRouteAnalysisErrorBody]:
        """Starts analyzing the routing path between the specified source and destination. For more information, see
        Route Analyzer.

        Args:
            global_network_id: The ID of the global network.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/global-networks/{GlobalNetworkId}/route-analyses"),
            path_params=[param[str]("GlobalNetworkId", global_network_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GlobalNetworksRouteAnalysesRequest | GlobalNetworksRouteAnalysesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartRouteAnalysisResponse],
            error_mapper=start_route_analysis_error_mapper,
            request_options=request_options,
        )

    async def update_attachment_nat_configuration(
        self,
        attachment_id: str,
        *,
        body: AttachmentsNatConfigurationRequest | AttachmentsNatConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAttachmentNatConfigurationResponse, UpdateAttachmentNatConfigurationErrorBody]:
        """Updates the NAT configuration of a core network attachment. You can enable or disable NAT gateway support,
        specify whether the core network installs system routes for the NAT CIDR blocks, and replace the NAT rules of
        the attachment. Specify at least one of NatGatewaySupport, NatSystemRouteSupport, or NatGatewayRules. Only the
        core network owner can update the NAT configuration of an attachment. The attachment must be in the AVAILABLE,
        PENDING_ATTACHMENT_ACCEPTANCE, or PENDING_TAG_ACCEPTANCE state. Changes are applied asynchronously, and the
        attachment is in the UPDATING state while they are applied. If the attachment is pending acceptance, the NAT
        configuration is stored and is applied after the attachment is accepted.

        Args:
            attachment_id: The ID of the attachment to update the NAT configuration for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/attachments/{AttachmentId}/nat-configuration"),
            path_params=[param[str]("AttachmentId", attachment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AttachmentsNatConfigurationRequest | AttachmentsNatConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAttachmentNatConfigurationResponse],
            error_mapper=update_attachment_nat_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_network_resource_metadata(
        self,
        global_network_id: str,
        resource_arn: str,
        *,
        body: (
            GlobalNetworksNetworkResourcesMetadataRequest | GlobalNetworksNetworkResourcesMetadataRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateNetworkResourceMetadataResponse, UpdateNetworkResourceMetadataErrorBody]:
        """Updates the resource metadata for the specified global network.

        Args:
            global_network_id: The ID of the global network.
            resource_arn: The ARN of the resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/global-networks/{GlobalNetworkId}/network-resources/{ResourceArn}/metadata"
            ),
            path_params=[param[str]("GlobalNetworkId", global_network_id), param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GlobalNetworksNetworkResourcesMetadataRequest | GlobalNetworksNetworkResourcesMetadataRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateNetworkResourceMetadataResponse],
            error_mapper=update_network_resource_metadata_error_mapper,
            request_options=request_options,
        )
