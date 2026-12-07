from . import enums
from .accept_attachment_response import AcceptAttachmentResponse, AcceptAttachmentResponseDict
from .access_denied_exception import AccessDeniedException, AccessDeniedExceptionDict
from .access_denied_exception_error import AccessDeniedExceptionError, AccessDeniedExceptionErrorDict
from .account_status import AccountStatus, AccountStatusDict
from .associate_connect_peer_response import AssociateConnectPeerResponse, AssociateConnectPeerResponseDict
from .associate_customer_gateway_response import AssociateCustomerGatewayResponse, AssociateCustomerGatewayResponseDict
from .associate_link_response import AssociateLinkResponse, AssociateLinkResponseDict
from .associate_transit_gateway_connect_peer_response import (
    AssociateTransitGatewayConnectPeerResponse,
    AssociateTransitGatewayConnectPeerResponseDict,
)
from .attachment import Attachment, AttachmentDict
from .attachment_error import AttachmentError, AttachmentErrorDict
from .attachment_nat_configuration import AttachmentNatConfiguration, AttachmentNatConfigurationDict
from .attachment_routing_policy_association_summary import (
    AttachmentRoutingPolicyAssociationSummary,
    AttachmentRoutingPolicyAssociationSummaryDict,
)
from .attachments_nat_configuration_request import (
    AttachmentsNatConfigurationRequest,
    AttachmentsNatConfigurationRequestDict,
)
from .aws_location import AwsLocation, AwsLocationDict
from .bandwidth import Bandwidth, BandwidthDict
from .bgp_options import BgpOptions, BgpOptionsDict
from .conflict_exception import ConflictException, ConflictExceptionDict
from .conflict_exception_error import ConflictExceptionError, ConflictExceptionErrorDict
from .connect_attachment import ConnectAttachment, ConnectAttachmentDict
from .connect_attachment_options import ConnectAttachmentOptions, ConnectAttachmentOptionsDict
from .connect_attachments_request import ConnectAttachmentsRequest, ConnectAttachmentsRequestDict
from .connect_peer import ConnectPeer, ConnectPeerDict
from .connect_peer_association import ConnectPeerAssociation, ConnectPeerAssociationDict
from .connect_peer_bgp_configuration import ConnectPeerBgpConfiguration, ConnectPeerBgpConfigurationDict
from .connect_peer_configuration import ConnectPeerConfiguration, ConnectPeerConfigurationDict
from .connect_peer_error import ConnectPeerError, ConnectPeerErrorDict
from .connect_peer_summary import ConnectPeerSummary, ConnectPeerSummaryDict
from .connect_peers_request import ConnectPeersRequest, ConnectPeersRequestDict
from .connection import Connection, ConnectionDict
from .connection_health import ConnectionHealth, ConnectionHealthDict
from .core_network import CoreNetwork, CoreNetworkDict
from .core_network_change import CoreNetworkChange, CoreNetworkChangeDict
from .core_network_change_event import CoreNetworkChangeEvent, CoreNetworkChangeEventDict
from .core_network_change_event_values import CoreNetworkChangeEventValues, CoreNetworkChangeEventValuesDict
from .core_network_change_values import CoreNetworkChangeValues, CoreNetworkChangeValuesDict
from .core_network_edge import CoreNetworkEdge, CoreNetworkEdgeDict
from .core_network_network_function_group import CoreNetworkNetworkFunctionGroup, CoreNetworkNetworkFunctionGroupDict
from .core_network_network_function_group_identifier import (
    CoreNetworkNetworkFunctionGroupIdentifier,
    CoreNetworkNetworkFunctionGroupIdentifierDict,
)
from .core_network_policy import CoreNetworkPolicy, CoreNetworkPolicyDict
from .core_network_policy_error import CoreNetworkPolicyError, CoreNetworkPolicyErrorDict
from .core_network_policy_exception import CoreNetworkPolicyException, CoreNetworkPolicyExceptionDict
from .core_network_policy_exception_error import CoreNetworkPolicyExceptionError, CoreNetworkPolicyExceptionErrorDict
from .core_network_policy_version import CoreNetworkPolicyVersion, CoreNetworkPolicyVersionDict
from .core_network_routing_information import CoreNetworkRoutingInformation, CoreNetworkRoutingInformationDict
from .core_network_segment import CoreNetworkSegment, CoreNetworkSegmentDict
from .core_network_segment_edge_identifier import CoreNetworkSegmentEdgeIdentifier, CoreNetworkSegmentEdgeIdentifierDict
from .core_network_summary import CoreNetworkSummary, CoreNetworkSummaryDict
from .core_networks_core_network_policy_request import (
    CoreNetworksCoreNetworkPolicyRequest,
    CoreNetworksCoreNetworkPolicyRequestDict,
)
from .core_networks_core_network_routing_information_request import (
    CoreNetworksCoreNetworkRoutingInformationRequest,
    CoreNetworksCoreNetworkRoutingInformationRequestDict,
)
from .core_networks_request import CoreNetworksRequest, CoreNetworksRequestDict
from .core_networks_request_update_core_network import (
    CoreNetworksRequestUpdateCoreNetwork,
    CoreNetworksRequestUpdateCoreNetworkDict,
)
from .create_connect_attachment_response import CreateConnectAttachmentResponse, CreateConnectAttachmentResponseDict
from .create_connect_peer_response import CreateConnectPeerResponse, CreateConnectPeerResponseDict
from .create_connection_response import CreateConnectionResponse, CreateConnectionResponseDict
from .create_core_network_prefix_list_association_response import (
    CreateCoreNetworkPrefixListAssociationResponse,
    CreateCoreNetworkPrefixListAssociationResponseDict,
)
from .create_core_network_response import CreateCoreNetworkResponse, CreateCoreNetworkResponseDict
from .create_device_response import CreateDeviceResponse, CreateDeviceResponseDict
from .create_direct_connect_gateway_attachment_response import (
    CreateDirectConnectGatewayAttachmentResponse,
    CreateDirectConnectGatewayAttachmentResponseDict,
)
from .create_global_network_response import CreateGlobalNetworkResponse, CreateGlobalNetworkResponseDict
from .create_link_response import CreateLinkResponse, CreateLinkResponseDict
from .create_site_response import CreateSiteResponse, CreateSiteResponseDict
from .create_site_to_site_vpn_attachment_response import (
    CreateSiteToSiteVpnAttachmentResponse,
    CreateSiteToSiteVpnAttachmentResponseDict,
)
from .create_transit_gateway_peering_response import (
    CreateTransitGatewayPeeringResponse,
    CreateTransitGatewayPeeringResponseDict,
)
from .create_transit_gateway_route_table_attachment_response import (
    CreateTransitGatewayRouteTableAttachmentResponse,
    CreateTransitGatewayRouteTableAttachmentResponseDict,
)
from .create_vpc_attachment_response import CreateVpcAttachmentResponse, CreateVpcAttachmentResponseDict
from .customer_gateway_association import CustomerGatewayAssociation, CustomerGatewayAssociationDict
from .delete_attachment_response import DeleteAttachmentResponse, DeleteAttachmentResponseDict
from .delete_connect_peer_response import DeleteConnectPeerResponse, DeleteConnectPeerResponseDict
from .delete_connection_response import DeleteConnectionResponse, DeleteConnectionResponseDict
from .delete_core_network_policy_version_response import (
    DeleteCoreNetworkPolicyVersionResponse,
    DeleteCoreNetworkPolicyVersionResponseDict,
)
from .delete_core_network_prefix_list_association_response import (
    DeleteCoreNetworkPrefixListAssociationResponse,
    DeleteCoreNetworkPrefixListAssociationResponseDict,
)
from .delete_core_network_response import DeleteCoreNetworkResponse, DeleteCoreNetworkResponseDict
from .delete_device_response import DeleteDeviceResponse, DeleteDeviceResponseDict
from .delete_global_network_response import DeleteGlobalNetworkResponse, DeleteGlobalNetworkResponseDict
from .delete_link_response import DeleteLinkResponse, DeleteLinkResponseDict
from .delete_peering_response import DeletePeeringResponse, DeletePeeringResponseDict
from .delete_site_response import DeleteSiteResponse, DeleteSiteResponseDict
from .deregister_transit_gateway_response import DeregisterTransitGatewayResponse, DeregisterTransitGatewayResponseDict
from .describe_global_networks_response import DescribeGlobalNetworksResponse, DescribeGlobalNetworksResponseDict
from .device import Device, DeviceDict
from .direct_connect_gateway_attachment import DirectConnectGatewayAttachment, DirectConnectGatewayAttachmentDict
from .direct_connect_gateway_attachments_request import (
    DirectConnectGatewayAttachmentsRequest,
    DirectConnectGatewayAttachmentsRequestDict,
)
from .direct_connect_gateway_attachments_request_update_direct_connect_gateway_attachment import (
    DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachment,
    DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachmentDict,
)
from .disassociate_connect_peer_response import DisassociateConnectPeerResponse, DisassociateConnectPeerResponseDict
from .disassociate_customer_gateway_response import (
    DisassociateCustomerGatewayResponse,
    DisassociateCustomerGatewayResponseDict,
)
from .disassociate_link_response import DisassociateLinkResponse, DisassociateLinkResponseDict
from .disassociate_transit_gateway_connect_peer_response import (
    DisassociateTransitGatewayConnectPeerResponse,
    DisassociateTransitGatewayConnectPeerResponseDict,
)
from .edge_override import EdgeOverride, EdgeOverrideDict
from .get_connect_attachment_response import GetConnectAttachmentResponse, GetConnectAttachmentResponseDict
from .get_connect_peer_associations_response import (
    GetConnectPeerAssociationsResponse,
    GetConnectPeerAssociationsResponseDict,
)
from .get_connect_peer_response import GetConnectPeerResponse, GetConnectPeerResponseDict
from .get_connections_response import GetConnectionsResponse, GetConnectionsResponseDict
from .get_core_network_change_events_response import (
    GetCoreNetworkChangeEventsResponse,
    GetCoreNetworkChangeEventsResponseDict,
)
from .get_core_network_change_set_response import GetCoreNetworkChangeSetResponse, GetCoreNetworkChangeSetResponseDict
from .get_core_network_policy_response import GetCoreNetworkPolicyResponse, GetCoreNetworkPolicyResponseDict
from .get_core_network_response import GetCoreNetworkResponse, GetCoreNetworkResponseDict
from .get_customer_gateway_associations_response import (
    GetCustomerGatewayAssociationsResponse,
    GetCustomerGatewayAssociationsResponseDict,
)
from .get_devices_response import GetDevicesResponse, GetDevicesResponseDict
from .get_direct_connect_gateway_attachment_response import (
    GetDirectConnectGatewayAttachmentResponse,
    GetDirectConnectGatewayAttachmentResponseDict,
)
from .get_link_associations_response import GetLinkAssociationsResponse, GetLinkAssociationsResponseDict
from .get_links_response import GetLinksResponse, GetLinksResponseDict
from .get_network_resource_counts_response import GetNetworkResourceCountsResponse, GetNetworkResourceCountsResponseDict
from .get_network_resource_relationships_response import (
    GetNetworkResourceRelationshipsResponse,
    GetNetworkResourceRelationshipsResponseDict,
)
from .get_network_resources_response import GetNetworkResourcesResponse, GetNetworkResourcesResponseDict
from .get_network_routes_response import GetNetworkRoutesResponse, GetNetworkRoutesResponseDict
from .get_network_telemetry_response import GetNetworkTelemetryResponse, GetNetworkTelemetryResponseDict
from .get_resource_policy_response import GetResourcePolicyResponse, GetResourcePolicyResponseDict
from .get_route_analysis_response import GetRouteAnalysisResponse, GetRouteAnalysisResponseDict
from .get_site_to_site_vpn_attachment_response import (
    GetSiteToSiteVpnAttachmentResponse,
    GetSiteToSiteVpnAttachmentResponseDict,
)
from .get_sites_response import GetSitesResponse, GetSitesResponseDict
from .get_transit_gateway_connect_peer_associations_response import (
    GetTransitGatewayConnectPeerAssociationsResponse,
    GetTransitGatewayConnectPeerAssociationsResponseDict,
)
from .get_transit_gateway_peering_response import GetTransitGatewayPeeringResponse, GetTransitGatewayPeeringResponseDict
from .get_transit_gateway_registrations_response import (
    GetTransitGatewayRegistrationsResponse,
    GetTransitGatewayRegistrationsResponseDict,
)
from .get_transit_gateway_route_table_attachment_response import (
    GetTransitGatewayRouteTableAttachmentResponse,
    GetTransitGatewayRouteTableAttachmentResponseDict,
)
from .get_vpc_attachment_response import GetVpcAttachmentResponse, GetVpcAttachmentResponseDict
from .global_network import GlobalNetwork, GlobalNetworkDict
from .global_networks_connect_peer_associations_request import (
    GlobalNetworksConnectPeerAssociationsRequest,
    GlobalNetworksConnectPeerAssociationsRequestDict,
)
from .global_networks_connections_request import GlobalNetworksConnectionsRequest, GlobalNetworksConnectionsRequestDict
from .global_networks_connections_request_update_connection import (
    GlobalNetworksConnectionsRequestUpdateConnection,
    GlobalNetworksConnectionsRequestUpdateConnectionDict,
)
from .global_networks_customer_gateway_associations_request import (
    GlobalNetworksCustomerGatewayAssociationsRequest,
    GlobalNetworksCustomerGatewayAssociationsRequestDict,
)
from .global_networks_devices_request import GlobalNetworksDevicesRequest, GlobalNetworksDevicesRequestDict
from .global_networks_devices_request_update_device import (
    GlobalNetworksDevicesRequestUpdateDevice,
    GlobalNetworksDevicesRequestUpdateDeviceDict,
)
from .global_networks_link_associations_request import (
    GlobalNetworksLinkAssociationsRequest,
    GlobalNetworksLinkAssociationsRequestDict,
)
from .global_networks_links_request import GlobalNetworksLinksRequest, GlobalNetworksLinksRequestDict
from .global_networks_links_request_update_link import (
    GlobalNetworksLinksRequestUpdateLink,
    GlobalNetworksLinksRequestUpdateLinkDict,
)
from .global_networks_network_resources_metadata_request import (
    GlobalNetworksNetworkResourcesMetadataRequest,
    GlobalNetworksNetworkResourcesMetadataRequestDict,
)
from .global_networks_network_routes_request import (
    GlobalNetworksNetworkRoutesRequest,
    GlobalNetworksNetworkRoutesRequestDict,
)
from .global_networks_request import GlobalNetworksRequest, GlobalNetworksRequestDict
from .global_networks_request_update_global_network import (
    GlobalNetworksRequestUpdateGlobalNetwork,
    GlobalNetworksRequestUpdateGlobalNetworkDict,
)
from .global_networks_route_analyses_request import (
    GlobalNetworksRouteAnalysesRequest,
    GlobalNetworksRouteAnalysesRequestDict,
)
from .global_networks_sites_request import GlobalNetworksSitesRequest, GlobalNetworksSitesRequestDict
from .global_networks_sites_request_update_site import (
    GlobalNetworksSitesRequestUpdateSite,
    GlobalNetworksSitesRequestUpdateSiteDict,
)
from .global_networks_transit_gateway_connect_peer_associations_request import (
    GlobalNetworksTransitGatewayConnectPeerAssociationsRequest,
    GlobalNetworksTransitGatewayConnectPeerAssociationsRequestDict,
)
from .global_networks_transit_gateway_registrations_request import (
    GlobalNetworksTransitGatewayRegistrationsRequest,
    GlobalNetworksTransitGatewayRegistrationsRequestDict,
)
from .internal_server_exception import InternalServerException, InternalServerExceptionDict
from .internal_server_exception_error import InternalServerExceptionError, InternalServerExceptionErrorDict
from .link import Link, LinkDict
from .link_association import LinkAssociation, LinkAssociationDict
from .list_attachment_nat_configurations_response import (
    ListAttachmentNatConfigurationsResponse,
    ListAttachmentNatConfigurationsResponseDict,
)
from .list_attachment_routing_policy_associations_response import (
    ListAttachmentRoutingPolicyAssociationsResponse,
    ListAttachmentRoutingPolicyAssociationsResponseDict,
)
from .list_attachments_response import ListAttachmentsResponse, ListAttachmentsResponseDict
from .list_connect_peers_response import ListConnectPeersResponse, ListConnectPeersResponseDict
from .list_core_network_policy_versions_response import (
    ListCoreNetworkPolicyVersionsResponse,
    ListCoreNetworkPolicyVersionsResponseDict,
)
from .list_core_network_prefix_list_associations_response import (
    ListCoreNetworkPrefixListAssociationsResponse,
    ListCoreNetworkPrefixListAssociationsResponseDict,
)
from .list_core_network_routing_information_response import (
    ListCoreNetworkRoutingInformationResponse,
    ListCoreNetworkRoutingInformationResponseDict,
)
from .list_core_networks_response import ListCoreNetworksResponse, ListCoreNetworksResponseDict
from .list_organization_service_access_status_response import (
    ListOrganizationServiceAccessStatusResponse,
    ListOrganizationServiceAccessStatusResponseDict,
)
from .list_peerings_response import ListPeeringsResponse, ListPeeringsResponseDict
from .list_tags_for_resource_response import ListTagsForResourceResponse, ListTagsForResourceResponseDict
from .location import Location, LocationDict
from .nat_configurations_request import NatConfigurationsRequest, NatConfigurationsRequestDict
from .nat_rule import NatRule, NatRuleDict
from .nat_rule_request import NatRuleRequest, NatRuleRequestDict
from .network_function_group import NetworkFunctionGroup, NetworkFunctionGroupDict
from .network_resource import NetworkResource, NetworkResourceDict
from .network_resource_count import NetworkResourceCount, NetworkResourceCountDict
from .network_resource_summary import NetworkResourceSummary, NetworkResourceSummaryDict
from .network_route import NetworkRoute, NetworkRouteDict
from .network_route_destination import NetworkRouteDestination, NetworkRouteDestinationDict
from .network_telemetry import NetworkTelemetry, NetworkTelemetryDict
from .organization_status import OrganizationStatus, OrganizationStatusDict
from .organizations_service_access_request import (
    OrganizationsServiceAccessRequest,
    OrganizationsServiceAccessRequestDict,
)
from .path_component import PathComponent, PathComponentDict
from .peering import Peering, PeeringDict
from .peering_error import PeeringError, PeeringErrorDict
from .permissions_error_context import PermissionsErrorContext, PermissionsErrorContextDict
from .prefix_list_association import PrefixListAssociation, PrefixListAssociationDict
from .prefix_list_request import PrefixListRequest, PrefixListRequestDict
from .proposed_network_function_group_change import (
    ProposedNetworkFunctionGroupChange,
    ProposedNetworkFunctionGroupChangeDict,
)
from .proposed_segment_change import ProposedSegmentChange, ProposedSegmentChangeDict
from .put_attachment_routing_policy_label_response import (
    PutAttachmentRoutingPolicyLabelResponse,
    PutAttachmentRoutingPolicyLabelResponseDict,
)
from .put_core_network_policy_response import PutCoreNetworkPolicyResponse, PutCoreNetworkPolicyResponseDict
from .register_transit_gateway_response import RegisterTransitGatewayResponse, RegisterTransitGatewayResponseDict
from .reject_attachment_response import RejectAttachmentResponse, RejectAttachmentResponseDict
from .relationship import Relationship, RelationshipDict
from .remove_attachment_routing_policy_label_response import (
    RemoveAttachmentRoutingPolicyLabelResponse,
    RemoveAttachmentRoutingPolicyLabelResponseDict,
)
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .resource_not_found_exception_error import ResourceNotFoundExceptionError, ResourceNotFoundExceptionErrorDict
from .resource_policy_request import ResourcePolicyRequest, ResourcePolicyRequestDict
from .restore_core_network_policy_version_response import (
    RestoreCoreNetworkPolicyVersionResponse,
    RestoreCoreNetworkPolicyVersionResponseDict,
)
from .route_analysis import RouteAnalysis, RouteAnalysisDict
from .route_analysis_completion import RouteAnalysisCompletion, RouteAnalysisCompletionDict
from .route_analysis_endpoint_options import RouteAnalysisEndpointOptions, RouteAnalysisEndpointOptionsDict
from .route_analysis_endpoint_options_specification import (
    RouteAnalysisEndpointOptionsSpecification,
    RouteAnalysisEndpointOptionsSpecificationDict,
)
from .route_analysis_path import RouteAnalysisPath, RouteAnalysisPathDict
from .route_table_identifier import RouteTableIdentifier, RouteTableIdentifierDict
from .routing_information_next_hop import RoutingInformationNextHop, RoutingInformationNextHopDict
from .routing_policy_association_detail import RoutingPolicyAssociationDetail, RoutingPolicyAssociationDetailDict
from .routing_policy_label_request import RoutingPolicyLabelRequest, RoutingPolicyLabelRequestDict
from .service_insertion_action import ServiceInsertionAction, ServiceInsertionActionDict
from .service_insertion_segments import ServiceInsertionSegments, ServiceInsertionSegmentsDict
from .service_quota_exceeded_exception import ServiceQuotaExceededException, ServiceQuotaExceededExceptionDict
from .service_quota_exceeded_exception_error import (
    ServiceQuotaExceededExceptionError,
    ServiceQuotaExceededExceptionErrorDict,
)
from .site import Site, SiteDict
from .site_to_site_vpn_attachment import SiteToSiteVpnAttachment, SiteToSiteVpnAttachmentDict
from .site_to_site_vpn_attachments_request import SiteToSiteVpnAttachmentsRequest, SiteToSiteVpnAttachmentsRequestDict
from .start_organization_service_access_update_response import (
    StartOrganizationServiceAccessUpdateResponse,
    StartOrganizationServiceAccessUpdateResponseDict,
)
from .start_route_analysis_response import StartRouteAnalysisResponse, StartRouteAnalysisResponseDict
from .tag_model import TagModel, TagModelDict
from .tags_request import TagsRequest, TagsRequestDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict
from .throttling_exception_error import ThrottlingExceptionError, ThrottlingExceptionErrorDict
from .transit_gateway_connect_peer_association import (
    TransitGatewayConnectPeerAssociation,
    TransitGatewayConnectPeerAssociationDict,
)
from .transit_gateway_peering import TransitGatewayPeering, TransitGatewayPeeringDict
from .transit_gateway_peerings_request import TransitGatewayPeeringsRequest, TransitGatewayPeeringsRequestDict
from .transit_gateway_registration import TransitGatewayRegistration, TransitGatewayRegistrationDict
from .transit_gateway_registration_state_reason import (
    TransitGatewayRegistrationStateReason,
    TransitGatewayRegistrationStateReasonDict,
)
from .transit_gateway_route_table_attachment import (
    TransitGatewayRouteTableAttachment,
    TransitGatewayRouteTableAttachmentDict,
)
from .transit_gateway_route_table_attachments_request import (
    TransitGatewayRouteTableAttachmentsRequest,
    TransitGatewayRouteTableAttachmentsRequestDict,
)
from .update_attachment_nat_configuration_response import (
    UpdateAttachmentNatConfigurationResponse,
    UpdateAttachmentNatConfigurationResponseDict,
)
from .update_connection_response import UpdateConnectionResponse, UpdateConnectionResponseDict
from .update_core_network_response import UpdateCoreNetworkResponse, UpdateCoreNetworkResponseDict
from .update_device_response import UpdateDeviceResponse, UpdateDeviceResponseDict
from .update_direct_connect_gateway_attachment_response import (
    UpdateDirectConnectGatewayAttachmentResponse,
    UpdateDirectConnectGatewayAttachmentResponseDict,
)
from .update_global_network_response import UpdateGlobalNetworkResponse, UpdateGlobalNetworkResponseDict
from .update_link_response import UpdateLinkResponse, UpdateLinkResponseDict
from .update_network_resource_metadata_response import (
    UpdateNetworkResourceMetadataResponse,
    UpdateNetworkResourceMetadataResponseDict,
)
from .update_site_response import UpdateSiteResponse, UpdateSiteResponseDict
from .update_vpc_attachment_response import UpdateVpcAttachmentResponse, UpdateVpcAttachmentResponseDict
from .validation_exception import ValidationException, ValidationExceptionDict
from .validation_exception_error import ValidationExceptionError, ValidationExceptionErrorDict
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict
from .via import Via, ViaDict
from .vpc_attachment import VpcAttachment, VpcAttachmentDict
from .vpc_attachments_request import VpcAttachmentsRequest, VpcAttachmentsRequestDict
from .vpc_attachments_request_update_vpc_attachment import (
    VpcAttachmentsRequestUpdateVpcAttachment,
    VpcAttachmentsRequestUpdateVpcAttachmentDict,
)
from .vpc_options import VpcOptions, VpcOptionsDict
from .when_sent_to import WhenSentTo, WhenSentToDict

__all__ = [
    "enums",
    "AcceptAttachmentResponse",
    "AcceptAttachmentResponseDict",
    "AccessDeniedException",
    "AccessDeniedExceptionDict",
    "AccessDeniedExceptionError",
    "AccessDeniedExceptionErrorDict",
    "AccountStatus",
    "AccountStatusDict",
    "AssociateConnectPeerResponse",
    "AssociateConnectPeerResponseDict",
    "AssociateCustomerGatewayResponse",
    "AssociateCustomerGatewayResponseDict",
    "AssociateLinkResponse",
    "AssociateLinkResponseDict",
    "AssociateTransitGatewayConnectPeerResponse",
    "AssociateTransitGatewayConnectPeerResponseDict",
    "Attachment",
    "AttachmentDict",
    "AttachmentError",
    "AttachmentErrorDict",
    "AttachmentNatConfiguration",
    "AttachmentNatConfigurationDict",
    "AttachmentRoutingPolicyAssociationSummary",
    "AttachmentRoutingPolicyAssociationSummaryDict",
    "AttachmentsNatConfigurationRequest",
    "AttachmentsNatConfigurationRequestDict",
    "AwsLocation",
    "AwsLocationDict",
    "Bandwidth",
    "BandwidthDict",
    "BgpOptions",
    "BgpOptionsDict",
    "ConflictException",
    "ConflictExceptionDict",
    "ConflictExceptionError",
    "ConflictExceptionErrorDict",
    "ConnectAttachment",
    "ConnectAttachmentDict",
    "ConnectAttachmentOptions",
    "ConnectAttachmentOptionsDict",
    "ConnectAttachmentsRequest",
    "ConnectAttachmentsRequestDict",
    "ConnectPeer",
    "ConnectPeerAssociation",
    "ConnectPeerAssociationDict",
    "ConnectPeerBgpConfiguration",
    "ConnectPeerBgpConfigurationDict",
    "ConnectPeerConfiguration",
    "ConnectPeerConfigurationDict",
    "ConnectPeerDict",
    "ConnectPeerError",
    "ConnectPeerErrorDict",
    "ConnectPeerSummary",
    "ConnectPeerSummaryDict",
    "ConnectPeersRequest",
    "ConnectPeersRequestDict",
    "Connection",
    "ConnectionDict",
    "ConnectionHealth",
    "ConnectionHealthDict",
    "CoreNetwork",
    "CoreNetworkChange",
    "CoreNetworkChangeDict",
    "CoreNetworkChangeEvent",
    "CoreNetworkChangeEventDict",
    "CoreNetworkChangeEventValues",
    "CoreNetworkChangeEventValuesDict",
    "CoreNetworkChangeValues",
    "CoreNetworkChangeValuesDict",
    "CoreNetworkDict",
    "CoreNetworkEdge",
    "CoreNetworkEdgeDict",
    "CoreNetworkNetworkFunctionGroup",
    "CoreNetworkNetworkFunctionGroupDict",
    "CoreNetworkNetworkFunctionGroupIdentifier",
    "CoreNetworkNetworkFunctionGroupIdentifierDict",
    "CoreNetworkPolicy",
    "CoreNetworkPolicyDict",
    "CoreNetworkPolicyError",
    "CoreNetworkPolicyErrorDict",
    "CoreNetworkPolicyException",
    "CoreNetworkPolicyExceptionDict",
    "CoreNetworkPolicyExceptionError",
    "CoreNetworkPolicyExceptionErrorDict",
    "CoreNetworkPolicyVersion",
    "CoreNetworkPolicyVersionDict",
    "CoreNetworkRoutingInformation",
    "CoreNetworkRoutingInformationDict",
    "CoreNetworkSegment",
    "CoreNetworkSegmentDict",
    "CoreNetworkSegmentEdgeIdentifier",
    "CoreNetworkSegmentEdgeIdentifierDict",
    "CoreNetworkSummary",
    "CoreNetworkSummaryDict",
    "CoreNetworksCoreNetworkPolicyRequest",
    "CoreNetworksCoreNetworkPolicyRequestDict",
    "CoreNetworksCoreNetworkRoutingInformationRequest",
    "CoreNetworksCoreNetworkRoutingInformationRequestDict",
    "CoreNetworksRequest",
    "CoreNetworksRequestDict",
    "CoreNetworksRequestUpdateCoreNetwork",
    "CoreNetworksRequestUpdateCoreNetworkDict",
    "CreateConnectAttachmentResponse",
    "CreateConnectAttachmentResponseDict",
    "CreateConnectPeerResponse",
    "CreateConnectPeerResponseDict",
    "CreateConnectionResponse",
    "CreateConnectionResponseDict",
    "CreateCoreNetworkPrefixListAssociationResponse",
    "CreateCoreNetworkPrefixListAssociationResponseDict",
    "CreateCoreNetworkResponse",
    "CreateCoreNetworkResponseDict",
    "CreateDeviceResponse",
    "CreateDeviceResponseDict",
    "CreateDirectConnectGatewayAttachmentResponse",
    "CreateDirectConnectGatewayAttachmentResponseDict",
    "CreateGlobalNetworkResponse",
    "CreateGlobalNetworkResponseDict",
    "CreateLinkResponse",
    "CreateLinkResponseDict",
    "CreateSiteResponse",
    "CreateSiteResponseDict",
    "CreateSiteToSiteVpnAttachmentResponse",
    "CreateSiteToSiteVpnAttachmentResponseDict",
    "CreateTransitGatewayPeeringResponse",
    "CreateTransitGatewayPeeringResponseDict",
    "CreateTransitGatewayRouteTableAttachmentResponse",
    "CreateTransitGatewayRouteTableAttachmentResponseDict",
    "CreateVpcAttachmentResponse",
    "CreateVpcAttachmentResponseDict",
    "CustomerGatewayAssociation",
    "CustomerGatewayAssociationDict",
    "DeleteAttachmentResponse",
    "DeleteAttachmentResponseDict",
    "DeleteConnectPeerResponse",
    "DeleteConnectPeerResponseDict",
    "DeleteConnectionResponse",
    "DeleteConnectionResponseDict",
    "DeleteCoreNetworkPolicyVersionResponse",
    "DeleteCoreNetworkPolicyVersionResponseDict",
    "DeleteCoreNetworkPrefixListAssociationResponse",
    "DeleteCoreNetworkPrefixListAssociationResponseDict",
    "DeleteCoreNetworkResponse",
    "DeleteCoreNetworkResponseDict",
    "DeleteDeviceResponse",
    "DeleteDeviceResponseDict",
    "DeleteGlobalNetworkResponse",
    "DeleteGlobalNetworkResponseDict",
    "DeleteLinkResponse",
    "DeleteLinkResponseDict",
    "DeletePeeringResponse",
    "DeletePeeringResponseDict",
    "DeleteSiteResponse",
    "DeleteSiteResponseDict",
    "DeregisterTransitGatewayResponse",
    "DeregisterTransitGatewayResponseDict",
    "DescribeGlobalNetworksResponse",
    "DescribeGlobalNetworksResponseDict",
    "Device",
    "DeviceDict",
    "DirectConnectGatewayAttachment",
    "DirectConnectGatewayAttachmentDict",
    "DirectConnectGatewayAttachmentsRequest",
    "DirectConnectGatewayAttachmentsRequestDict",
    "DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachment",
    "DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachmentDict",
    "DisassociateConnectPeerResponse",
    "DisassociateConnectPeerResponseDict",
    "DisassociateCustomerGatewayResponse",
    "DisassociateCustomerGatewayResponseDict",
    "DisassociateLinkResponse",
    "DisassociateLinkResponseDict",
    "DisassociateTransitGatewayConnectPeerResponse",
    "DisassociateTransitGatewayConnectPeerResponseDict",
    "EdgeOverride",
    "EdgeOverrideDict",
    "GetConnectAttachmentResponse",
    "GetConnectAttachmentResponseDict",
    "GetConnectPeerAssociationsResponse",
    "GetConnectPeerAssociationsResponseDict",
    "GetConnectPeerResponse",
    "GetConnectPeerResponseDict",
    "GetConnectionsResponse",
    "GetConnectionsResponseDict",
    "GetCoreNetworkChangeEventsResponse",
    "GetCoreNetworkChangeEventsResponseDict",
    "GetCoreNetworkChangeSetResponse",
    "GetCoreNetworkChangeSetResponseDict",
    "GetCoreNetworkPolicyResponse",
    "GetCoreNetworkPolicyResponseDict",
    "GetCoreNetworkResponse",
    "GetCoreNetworkResponseDict",
    "GetCustomerGatewayAssociationsResponse",
    "GetCustomerGatewayAssociationsResponseDict",
    "GetDevicesResponse",
    "GetDevicesResponseDict",
    "GetDirectConnectGatewayAttachmentResponse",
    "GetDirectConnectGatewayAttachmentResponseDict",
    "GetLinkAssociationsResponse",
    "GetLinkAssociationsResponseDict",
    "GetLinksResponse",
    "GetLinksResponseDict",
    "GetNetworkResourceCountsResponse",
    "GetNetworkResourceCountsResponseDict",
    "GetNetworkResourceRelationshipsResponse",
    "GetNetworkResourceRelationshipsResponseDict",
    "GetNetworkResourcesResponse",
    "GetNetworkResourcesResponseDict",
    "GetNetworkRoutesResponse",
    "GetNetworkRoutesResponseDict",
    "GetNetworkTelemetryResponse",
    "GetNetworkTelemetryResponseDict",
    "GetResourcePolicyResponse",
    "GetResourcePolicyResponseDict",
    "GetRouteAnalysisResponse",
    "GetRouteAnalysisResponseDict",
    "GetSiteToSiteVpnAttachmentResponse",
    "GetSiteToSiteVpnAttachmentResponseDict",
    "GetSitesResponse",
    "GetSitesResponseDict",
    "GetTransitGatewayConnectPeerAssociationsResponse",
    "GetTransitGatewayConnectPeerAssociationsResponseDict",
    "GetTransitGatewayPeeringResponse",
    "GetTransitGatewayPeeringResponseDict",
    "GetTransitGatewayRegistrationsResponse",
    "GetTransitGatewayRegistrationsResponseDict",
    "GetTransitGatewayRouteTableAttachmentResponse",
    "GetTransitGatewayRouteTableAttachmentResponseDict",
    "GetVpcAttachmentResponse",
    "GetVpcAttachmentResponseDict",
    "GlobalNetwork",
    "GlobalNetworkDict",
    "GlobalNetworksConnectPeerAssociationsRequest",
    "GlobalNetworksConnectPeerAssociationsRequestDict",
    "GlobalNetworksConnectionsRequest",
    "GlobalNetworksConnectionsRequestDict",
    "GlobalNetworksConnectionsRequestUpdateConnection",
    "GlobalNetworksConnectionsRequestUpdateConnectionDict",
    "GlobalNetworksCustomerGatewayAssociationsRequest",
    "GlobalNetworksCustomerGatewayAssociationsRequestDict",
    "GlobalNetworksDevicesRequest",
    "GlobalNetworksDevicesRequestDict",
    "GlobalNetworksDevicesRequestUpdateDevice",
    "GlobalNetworksDevicesRequestUpdateDeviceDict",
    "GlobalNetworksLinkAssociationsRequest",
    "GlobalNetworksLinkAssociationsRequestDict",
    "GlobalNetworksLinksRequest",
    "GlobalNetworksLinksRequestDict",
    "GlobalNetworksLinksRequestUpdateLink",
    "GlobalNetworksLinksRequestUpdateLinkDict",
    "GlobalNetworksNetworkResourcesMetadataRequest",
    "GlobalNetworksNetworkResourcesMetadataRequestDict",
    "GlobalNetworksNetworkRoutesRequest",
    "GlobalNetworksNetworkRoutesRequestDict",
    "GlobalNetworksRequest",
    "GlobalNetworksRequestDict",
    "GlobalNetworksRequestUpdateGlobalNetwork",
    "GlobalNetworksRequestUpdateGlobalNetworkDict",
    "GlobalNetworksRouteAnalysesRequest",
    "GlobalNetworksRouteAnalysesRequestDict",
    "GlobalNetworksSitesRequest",
    "GlobalNetworksSitesRequestDict",
    "GlobalNetworksSitesRequestUpdateSite",
    "GlobalNetworksSitesRequestUpdateSiteDict",
    "GlobalNetworksTransitGatewayConnectPeerAssociationsRequest",
    "GlobalNetworksTransitGatewayConnectPeerAssociationsRequestDict",
    "GlobalNetworksTransitGatewayRegistrationsRequest",
    "GlobalNetworksTransitGatewayRegistrationsRequestDict",
    "InternalServerException",
    "InternalServerExceptionDict",
    "InternalServerExceptionError",
    "InternalServerExceptionErrorDict",
    "Link",
    "LinkAssociation",
    "LinkAssociationDict",
    "LinkDict",
    "ListAttachmentNatConfigurationsResponse",
    "ListAttachmentNatConfigurationsResponseDict",
    "ListAttachmentRoutingPolicyAssociationsResponse",
    "ListAttachmentRoutingPolicyAssociationsResponseDict",
    "ListAttachmentsResponse",
    "ListAttachmentsResponseDict",
    "ListConnectPeersResponse",
    "ListConnectPeersResponseDict",
    "ListCoreNetworkPolicyVersionsResponse",
    "ListCoreNetworkPolicyVersionsResponseDict",
    "ListCoreNetworkPrefixListAssociationsResponse",
    "ListCoreNetworkPrefixListAssociationsResponseDict",
    "ListCoreNetworkRoutingInformationResponse",
    "ListCoreNetworkRoutingInformationResponseDict",
    "ListCoreNetworksResponse",
    "ListCoreNetworksResponseDict",
    "ListOrganizationServiceAccessStatusResponse",
    "ListOrganizationServiceAccessStatusResponseDict",
    "ListPeeringsResponse",
    "ListPeeringsResponseDict",
    "ListTagsForResourceResponse",
    "ListTagsForResourceResponseDict",
    "Location",
    "LocationDict",
    "NatConfigurationsRequest",
    "NatConfigurationsRequestDict",
    "NatRule",
    "NatRuleDict",
    "NatRuleRequest",
    "NatRuleRequestDict",
    "NetworkFunctionGroup",
    "NetworkFunctionGroupDict",
    "NetworkResource",
    "NetworkResourceCount",
    "NetworkResourceCountDict",
    "NetworkResourceDict",
    "NetworkResourceSummary",
    "NetworkResourceSummaryDict",
    "NetworkRoute",
    "NetworkRouteDestination",
    "NetworkRouteDestinationDict",
    "NetworkRouteDict",
    "NetworkTelemetry",
    "NetworkTelemetryDict",
    "OrganizationStatus",
    "OrganizationStatusDict",
    "OrganizationsServiceAccessRequest",
    "OrganizationsServiceAccessRequestDict",
    "PathComponent",
    "PathComponentDict",
    "Peering",
    "PeeringDict",
    "PeeringError",
    "PeeringErrorDict",
    "PermissionsErrorContext",
    "PermissionsErrorContextDict",
    "PrefixListAssociation",
    "PrefixListAssociationDict",
    "PrefixListRequest",
    "PrefixListRequestDict",
    "ProposedNetworkFunctionGroupChange",
    "ProposedNetworkFunctionGroupChangeDict",
    "ProposedSegmentChange",
    "ProposedSegmentChangeDict",
    "PutAttachmentRoutingPolicyLabelResponse",
    "PutAttachmentRoutingPolicyLabelResponseDict",
    "PutCoreNetworkPolicyResponse",
    "PutCoreNetworkPolicyResponseDict",
    "RegisterTransitGatewayResponse",
    "RegisterTransitGatewayResponseDict",
    "RejectAttachmentResponse",
    "RejectAttachmentResponseDict",
    "Relationship",
    "RelationshipDict",
    "RemoveAttachmentRoutingPolicyLabelResponse",
    "RemoveAttachmentRoutingPolicyLabelResponseDict",
    "ResourceNotFoundException",
    "ResourceNotFoundExceptionDict",
    "ResourceNotFoundExceptionError",
    "ResourceNotFoundExceptionErrorDict",
    "ResourcePolicyRequest",
    "ResourcePolicyRequestDict",
    "RestoreCoreNetworkPolicyVersionResponse",
    "RestoreCoreNetworkPolicyVersionResponseDict",
    "RouteAnalysis",
    "RouteAnalysisCompletion",
    "RouteAnalysisCompletionDict",
    "RouteAnalysisDict",
    "RouteAnalysisEndpointOptions",
    "RouteAnalysisEndpointOptionsDict",
    "RouteAnalysisEndpointOptionsSpecification",
    "RouteAnalysisEndpointOptionsSpecificationDict",
    "RouteAnalysisPath",
    "RouteAnalysisPathDict",
    "RouteTableIdentifier",
    "RouteTableIdentifierDict",
    "RoutingInformationNextHop",
    "RoutingInformationNextHopDict",
    "RoutingPolicyAssociationDetail",
    "RoutingPolicyAssociationDetailDict",
    "RoutingPolicyLabelRequest",
    "RoutingPolicyLabelRequestDict",
    "ServiceInsertionAction",
    "ServiceInsertionActionDict",
    "ServiceInsertionSegments",
    "ServiceInsertionSegmentsDict",
    "ServiceQuotaExceededException",
    "ServiceQuotaExceededExceptionDict",
    "ServiceQuotaExceededExceptionError",
    "ServiceQuotaExceededExceptionErrorDict",
    "Site",
    "SiteDict",
    "SiteToSiteVpnAttachment",
    "SiteToSiteVpnAttachmentDict",
    "SiteToSiteVpnAttachmentsRequest",
    "SiteToSiteVpnAttachmentsRequestDict",
    "StartOrganizationServiceAccessUpdateResponse",
    "StartOrganizationServiceAccessUpdateResponseDict",
    "StartRouteAnalysisResponse",
    "StartRouteAnalysisResponseDict",
    "TagModel",
    "TagModelDict",
    "TagsRequest",
    "TagsRequestDict",
    "ThrottlingException",
    "ThrottlingExceptionDict",
    "ThrottlingExceptionError",
    "ThrottlingExceptionErrorDict",
    "TransitGatewayConnectPeerAssociation",
    "TransitGatewayConnectPeerAssociationDict",
    "TransitGatewayPeering",
    "TransitGatewayPeeringDict",
    "TransitGatewayPeeringsRequest",
    "TransitGatewayPeeringsRequestDict",
    "TransitGatewayRegistration",
    "TransitGatewayRegistrationDict",
    "TransitGatewayRegistrationStateReason",
    "TransitGatewayRegistrationStateReasonDict",
    "TransitGatewayRouteTableAttachment",
    "TransitGatewayRouteTableAttachmentDict",
    "TransitGatewayRouteTableAttachmentsRequest",
    "TransitGatewayRouteTableAttachmentsRequestDict",
    "UpdateAttachmentNatConfigurationResponse",
    "UpdateAttachmentNatConfigurationResponseDict",
    "UpdateConnectionResponse",
    "UpdateConnectionResponseDict",
    "UpdateCoreNetworkResponse",
    "UpdateCoreNetworkResponseDict",
    "UpdateDeviceResponse",
    "UpdateDeviceResponseDict",
    "UpdateDirectConnectGatewayAttachmentResponse",
    "UpdateDirectConnectGatewayAttachmentResponseDict",
    "UpdateGlobalNetworkResponse",
    "UpdateGlobalNetworkResponseDict",
    "UpdateLinkResponse",
    "UpdateLinkResponseDict",
    "UpdateNetworkResourceMetadataResponse",
    "UpdateNetworkResourceMetadataResponseDict",
    "UpdateSiteResponse",
    "UpdateSiteResponseDict",
    "UpdateVpcAttachmentResponse",
    "UpdateVpcAttachmentResponseDict",
    "ValidationException",
    "ValidationExceptionDict",
    "ValidationExceptionError",
    "ValidationExceptionErrorDict",
    "ValidationExceptionField",
    "ValidationExceptionFieldDict",
    "Via",
    "ViaDict",
    "VpcAttachment",
    "VpcAttachmentDict",
    "VpcAttachmentsRequest",
    "VpcAttachmentsRequestDict",
    "VpcAttachmentsRequestUpdateVpcAttachment",
    "VpcAttachmentsRequestUpdateVpcAttachmentDict",
    "VpcOptions",
    "VpcOptionsDict",
    "WhenSentTo",
    "WhenSentToDict",
]
