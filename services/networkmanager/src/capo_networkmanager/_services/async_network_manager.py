"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkManager``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_networkmanager._auth._signers
import capo_networkmanager._auth._sigv4
from capo_networkmanager._auth._identity import Credentials
from capo_networkmanager._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_networkmanager._auth._zapros_handler import AuthMiddleware
from capo_networkmanager._pagination import resolve_path as _resolve_path
from capo_networkmanager._services._aws_config import aaws_config
from capo_networkmanager._services._pipeline import (
    AsyncInterceptor,
    AsyncOperationOptions,
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    RateLimiter,
    RetryQuota,
    aexecute_pipeline,
    alog_operation,
    arate_limit,
    aretry,
)

if TYPE_CHECKING:
    import capo_networkmanager.types.accept_attachment_request
    import capo_networkmanager.types.accept_attachment_response
    import capo_networkmanager.types.action
    import capo_networkmanager.types.associate_connect_peer_request
    import capo_networkmanager.types.associate_connect_peer_response
    import capo_networkmanager.types.associate_context_store_request
    import capo_networkmanager.types.associate_context_store_response
    import capo_networkmanager.types.associate_customer_gateway_request
    import capo_networkmanager.types.associate_customer_gateway_response
    import capo_networkmanager.types.associate_link_request
    import capo_networkmanager.types.associate_link_response
    import capo_networkmanager.types.associate_network_scope_principal_request
    import capo_networkmanager.types.associate_network_scope_principal_response
    import capo_networkmanager.types.associate_transit_gateway_connect_peer_request
    import capo_networkmanager.types.associate_transit_gateway_connect_peer_response
    import capo_networkmanager.types.attachment
    import capo_networkmanager.types.attachment_id
    import capo_networkmanager.types.attachment_nat_configuration
    import capo_networkmanager.types.attachment_routing_policy_association_summary
    import capo_networkmanager.types.attachment_state
    import capo_networkmanager.types.attachment_type
    import capo_networkmanager.types.aws_account_id
    import capo_networkmanager.types.aws_location
    import capo_networkmanager.types.bandwidth
    import capo_networkmanager.types.bgp_options
    import capo_networkmanager.types.boolean
    import capo_networkmanager.types.boxed_boolean
    import capo_networkmanager.types.client_token
    import capo_networkmanager.types.connect_attachment_options
    import capo_networkmanager.types.connect_peer_association
    import capo_networkmanager.types.connect_peer_id
    import capo_networkmanager.types.connect_peer_id_list
    import capo_networkmanager.types.connect_peer_summary
    import capo_networkmanager.types.connection
    import capo_networkmanager.types.connection_id
    import capo_networkmanager.types.connection_id_list
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.constrained_string_list
    import capo_networkmanager.types.context_change
    import capo_networkmanager.types.context_entry
    import capo_networkmanager.types.context_store
    import capo_networkmanager.types.context_store_association
    import capo_networkmanager.types.context_store_id
    import capo_networkmanager.types.core_network_change
    import capo_networkmanager.types.core_network_change_event
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.core_network_policy_alias
    import capo_networkmanager.types.core_network_policy_document
    import capo_networkmanager.types.core_network_policy_version
    import capo_networkmanager.types.core_network_routing_information
    import capo_networkmanager.types.core_network_summary
    import capo_networkmanager.types.create_connect_attachment_request
    import capo_networkmanager.types.create_connect_attachment_response
    import capo_networkmanager.types.create_connect_peer_request
    import capo_networkmanager.types.create_connect_peer_response
    import capo_networkmanager.types.create_connection_request
    import capo_networkmanager.types.create_connection_response
    import capo_networkmanager.types.create_context_store_request
    import capo_networkmanager.types.create_context_store_response
    import capo_networkmanager.types.create_core_network_prefix_list_association_request
    import capo_networkmanager.types.create_core_network_prefix_list_association_response
    import capo_networkmanager.types.create_core_network_request
    import capo_networkmanager.types.create_core_network_response
    import capo_networkmanager.types.create_device_request
    import capo_networkmanager.types.create_device_response
    import capo_networkmanager.types.create_direct_connect_gateway_attachment_request
    import capo_networkmanager.types.create_direct_connect_gateway_attachment_response
    import capo_networkmanager.types.create_global_network_request
    import capo_networkmanager.types.create_global_network_response
    import capo_networkmanager.types.create_link_request
    import capo_networkmanager.types.create_link_response
    import capo_networkmanager.types.create_network_scope_request
    import capo_networkmanager.types.create_network_scope_response
    import capo_networkmanager.types.create_site_request
    import capo_networkmanager.types.create_site_response
    import capo_networkmanager.types.create_site_to_site_vpn_attachment_request
    import capo_networkmanager.types.create_site_to_site_vpn_attachment_response
    import capo_networkmanager.types.create_sse_connect_attachment_request
    import capo_networkmanager.types.create_sse_connect_attachment_response
    import capo_networkmanager.types.create_sse_connect_request
    import capo_networkmanager.types.create_sse_connect_response
    import capo_networkmanager.types.create_sse_connect_transit_gateway_attachment_request
    import capo_networkmanager.types.create_sse_connect_transit_gateway_attachment_response
    import capo_networkmanager.types.create_transit_gateway_peering_request
    import capo_networkmanager.types.create_transit_gateway_peering_response
    import capo_networkmanager.types.create_transit_gateway_route_table_attachment_request
    import capo_networkmanager.types.create_transit_gateway_route_table_attachment_response
    import capo_networkmanager.types.create_vpc_attachment_request
    import capo_networkmanager.types.create_vpc_attachment_response
    import capo_networkmanager.types.customer_gateway_arn
    import capo_networkmanager.types.customer_gateway_arn_list
    import capo_networkmanager.types.customer_gateway_association
    import capo_networkmanager.types.delete_attachment_request
    import capo_networkmanager.types.delete_attachment_response
    import capo_networkmanager.types.delete_connect_peer_request
    import capo_networkmanager.types.delete_connect_peer_response
    import capo_networkmanager.types.delete_connection_request
    import capo_networkmanager.types.delete_connection_response
    import capo_networkmanager.types.delete_context_store_request
    import capo_networkmanager.types.delete_context_store_response
    import capo_networkmanager.types.delete_core_network_policy_version_request
    import capo_networkmanager.types.delete_core_network_policy_version_response
    import capo_networkmanager.types.delete_core_network_prefix_list_association_request
    import capo_networkmanager.types.delete_core_network_prefix_list_association_response
    import capo_networkmanager.types.delete_core_network_request
    import capo_networkmanager.types.delete_core_network_response
    import capo_networkmanager.types.delete_device_request
    import capo_networkmanager.types.delete_device_response
    import capo_networkmanager.types.delete_global_network_request
    import capo_networkmanager.types.delete_global_network_response
    import capo_networkmanager.types.delete_link_request
    import capo_networkmanager.types.delete_link_response
    import capo_networkmanager.types.delete_network_scope_request
    import capo_networkmanager.types.delete_network_scope_response
    import capo_networkmanager.types.delete_peering_request
    import capo_networkmanager.types.delete_peering_response
    import capo_networkmanager.types.delete_resource_policy_request
    import capo_networkmanager.types.delete_resource_policy_response
    import capo_networkmanager.types.delete_site_request
    import capo_networkmanager.types.delete_site_response
    import capo_networkmanager.types.delete_sse_connect_request
    import capo_networkmanager.types.delete_sse_connect_response
    import capo_networkmanager.types.delete_sse_connect_transit_gateway_attachment_request
    import capo_networkmanager.types.delete_sse_connect_transit_gateway_attachment_response
    import capo_networkmanager.types.deregister_transit_gateway_request
    import capo_networkmanager.types.deregister_transit_gateway_response
    import capo_networkmanager.types.describe_global_networks_request
    import capo_networkmanager.types.describe_global_networks_response
    import capo_networkmanager.types.device
    import capo_networkmanager.types.device_id
    import capo_networkmanager.types.device_id_list
    import capo_networkmanager.types.direct_connect_gateway_arn
    import capo_networkmanager.types.disassociate_connect_peer_request
    import capo_networkmanager.types.disassociate_connect_peer_response
    import capo_networkmanager.types.disassociate_context_store_request
    import capo_networkmanager.types.disassociate_context_store_response
    import capo_networkmanager.types.disassociate_customer_gateway_request
    import capo_networkmanager.types.disassociate_customer_gateway_response
    import capo_networkmanager.types.disassociate_link_request
    import capo_networkmanager.types.disassociate_link_response
    import capo_networkmanager.types.disassociate_network_scope_principal_request
    import capo_networkmanager.types.disassociate_network_scope_principal_response
    import capo_networkmanager.types.disassociate_transit_gateway_connect_peer_request
    import capo_networkmanager.types.disassociate_transit_gateway_connect_peer_response
    import capo_networkmanager.types.dry_run_filter_map
    import capo_networkmanager.types.dry_run_route_change_state_list
    import capo_networkmanager.types.dry_run_route_filter_list
    import capo_networkmanager.types.dry_run_route_state_list
    import capo_networkmanager.types.dry_run_route_type_list
    import capo_networkmanager.types.execute_core_network_change_set_request
    import capo_networkmanager.types.execute_core_network_change_set_response
    import capo_networkmanager.types.external_region_code
    import capo_networkmanager.types.external_region_code_list
    import capo_networkmanager.types.filter_map
    import capo_networkmanager.types.get_connect_attachment_request
    import capo_networkmanager.types.get_connect_attachment_response
    import capo_networkmanager.types.get_connect_peer_associations_request
    import capo_networkmanager.types.get_connect_peer_associations_response
    import capo_networkmanager.types.get_connect_peer_request
    import capo_networkmanager.types.get_connect_peer_response
    import capo_networkmanager.types.get_connections_request
    import capo_networkmanager.types.get_connections_response
    import capo_networkmanager.types.get_context_store_association_request
    import capo_networkmanager.types.get_context_store_association_response
    import capo_networkmanager.types.get_context_store_request
    import capo_networkmanager.types.get_context_store_response
    import capo_networkmanager.types.get_context_version_request
    import capo_networkmanager.types.get_context_version_response
    import capo_networkmanager.types.get_core_network_change_events_request
    import capo_networkmanager.types.get_core_network_change_events_response
    import capo_networkmanager.types.get_core_network_change_set_request
    import capo_networkmanager.types.get_core_network_change_set_response
    import capo_networkmanager.types.get_core_network_policy_request
    import capo_networkmanager.types.get_core_network_policy_response
    import capo_networkmanager.types.get_core_network_request
    import capo_networkmanager.types.get_core_network_response
    import capo_networkmanager.types.get_customer_gateway_associations_request
    import capo_networkmanager.types.get_customer_gateway_associations_response
    import capo_networkmanager.types.get_devices_request
    import capo_networkmanager.types.get_devices_response
    import capo_networkmanager.types.get_direct_connect_gateway_attachment_request
    import capo_networkmanager.types.get_direct_connect_gateway_attachment_response
    import capo_networkmanager.types.get_link_associations_request
    import capo_networkmanager.types.get_link_associations_response
    import capo_networkmanager.types.get_links_request
    import capo_networkmanager.types.get_links_response
    import capo_networkmanager.types.get_network_resource_counts_request
    import capo_networkmanager.types.get_network_resource_counts_response
    import capo_networkmanager.types.get_network_resource_relationships_request
    import capo_networkmanager.types.get_network_resource_relationships_response
    import capo_networkmanager.types.get_network_resources_request
    import capo_networkmanager.types.get_network_resources_response
    import capo_networkmanager.types.get_network_routes_request
    import capo_networkmanager.types.get_network_routes_response
    import capo_networkmanager.types.get_network_scope_request
    import capo_networkmanager.types.get_network_scope_response
    import capo_networkmanager.types.get_network_telemetry_request
    import capo_networkmanager.types.get_network_telemetry_response
    import capo_networkmanager.types.get_resource_policy_request
    import capo_networkmanager.types.get_resource_policy_response
    import capo_networkmanager.types.get_route_analysis_request
    import capo_networkmanager.types.get_route_analysis_response
    import capo_networkmanager.types.get_site_to_site_vpn_attachment_request
    import capo_networkmanager.types.get_site_to_site_vpn_attachment_response
    import capo_networkmanager.types.get_sites_request
    import capo_networkmanager.types.get_sites_response
    import capo_networkmanager.types.get_sse_connect_attachment_request
    import capo_networkmanager.types.get_sse_connect_attachment_response
    import capo_networkmanager.types.get_sse_connect_request
    import capo_networkmanager.types.get_sse_connect_response
    import capo_networkmanager.types.get_sse_connect_routes_request
    import capo_networkmanager.types.get_sse_connect_routes_response
    import capo_networkmanager.types.get_sse_connect_transit_gateway_attachment_request
    import capo_networkmanager.types.get_sse_connect_transit_gateway_attachment_response
    import capo_networkmanager.types.get_transit_gateway_connect_peer_associations_request
    import capo_networkmanager.types.get_transit_gateway_connect_peer_associations_response
    import capo_networkmanager.types.get_transit_gateway_peering_request
    import capo_networkmanager.types.get_transit_gateway_peering_response
    import capo_networkmanager.types.get_transit_gateway_registrations_request
    import capo_networkmanager.types.get_transit_gateway_registrations_response
    import capo_networkmanager.types.get_transit_gateway_route_table_attachment_request
    import capo_networkmanager.types.get_transit_gateway_route_table_attachment_response
    import capo_networkmanager.types.get_vpc_attachment_request
    import capo_networkmanager.types.get_vpc_attachment_response
    import capo_networkmanager.types.global_network
    import capo_networkmanager.types.global_network_id
    import capo_networkmanager.types.global_network_id_list
    import capo_networkmanager.types.integer
    import capo_networkmanager.types.ip_address
    import capo_networkmanager.types.link
    import capo_networkmanager.types.link_association
    import capo_networkmanager.types.link_id
    import capo_networkmanager.types.link_id_list
    import capo_networkmanager.types.list_attachment_nat_configurations_request
    import capo_networkmanager.types.list_attachment_nat_configurations_response
    import capo_networkmanager.types.list_attachment_routing_policy_associations_request
    import capo_networkmanager.types.list_attachment_routing_policy_associations_response
    import capo_networkmanager.types.list_attachments_request
    import capo_networkmanager.types.list_attachments_response
    import capo_networkmanager.types.list_connect_peers_request
    import capo_networkmanager.types.list_connect_peers_response
    import capo_networkmanager.types.list_context_changes_request
    import capo_networkmanager.types.list_context_changes_response
    import capo_networkmanager.types.list_context_store_associations_request
    import capo_networkmanager.types.list_context_store_associations_response
    import capo_networkmanager.types.list_context_stores_request
    import capo_networkmanager.types.list_context_stores_response
    import capo_networkmanager.types.list_contexts_request
    import capo_networkmanager.types.list_contexts_response
    import capo_networkmanager.types.list_core_network_dry_run_routes_request
    import capo_networkmanager.types.list_core_network_dry_run_routes_response
    import capo_networkmanager.types.list_core_network_policy_versions_request
    import capo_networkmanager.types.list_core_network_policy_versions_response
    import capo_networkmanager.types.list_core_network_prefix_list_associations_request
    import capo_networkmanager.types.list_core_network_prefix_list_associations_response
    import capo_networkmanager.types.list_core_network_routing_information_request
    import capo_networkmanager.types.list_core_network_routing_information_response
    import capo_networkmanager.types.list_core_networks_request
    import capo_networkmanager.types.list_core_networks_response
    import capo_networkmanager.types.list_network_scope_principals_request
    import capo_networkmanager.types.list_network_scope_principals_response
    import capo_networkmanager.types.list_network_scopes_request
    import capo_networkmanager.types.list_network_scopes_response
    import capo_networkmanager.types.list_organization_service_access_status_request
    import capo_networkmanager.types.list_organization_service_access_status_response
    import capo_networkmanager.types.list_peerings_request
    import capo_networkmanager.types.list_peerings_response
    import capo_networkmanager.types.list_sse_connect_transit_gateway_attachments_request
    import capo_networkmanager.types.list_sse_connect_transit_gateway_attachments_response
    import capo_networkmanager.types.list_sse_connects_request
    import capo_networkmanager.types.list_sse_connects_response
    import capo_networkmanager.types.list_sse_regions_request
    import capo_networkmanager.types.list_sse_regions_response
    import capo_networkmanager.types.list_tags_for_resource_request
    import capo_networkmanager.types.list_tags_for_resource_response
    import capo_networkmanager.types.location
    import capo_networkmanager.types.max_results
    import capo_networkmanager.types.nat_gateway_support_value
    import capo_networkmanager.types.nat_rule_request_list
    import capo_networkmanager.types.network_resource
    import capo_networkmanager.types.network_resource_count
    import capo_networkmanager.types.network_resource_metadata_map
    import capo_networkmanager.types.network_route
    import capo_networkmanager.types.network_scope_access_mode
    import capo_networkmanager.types.network_scope_id
    import capo_networkmanager.types.network_scope_principal
    import capo_networkmanager.types.network_scope_region_list
    import capo_networkmanager.types.network_scope_summary
    import capo_networkmanager.types.network_telemetry
    import capo_networkmanager.types.next_token
    import capo_networkmanager.types.peering
    import capo_networkmanager.types.peering_id
    import capo_networkmanager.types.peering_state
    import capo_networkmanager.types.peering_type
    import capo_networkmanager.types.prefix_list_arn
    import capo_networkmanager.types.prefix_list_association
    import capo_networkmanager.types.principal
    import capo_networkmanager.types.principal_list
    import capo_networkmanager.types.put_attachment_routing_policy_label_request
    import capo_networkmanager.types.put_attachment_routing_policy_label_response
    import capo_networkmanager.types.put_core_network_policy_request
    import capo_networkmanager.types.put_core_network_policy_response
    import capo_networkmanager.types.put_resource_policy_request
    import capo_networkmanager.types.put_resource_policy_response
    import capo_networkmanager.types.register_transit_gateway_request
    import capo_networkmanager.types.register_transit_gateway_response
    import capo_networkmanager.types.reject_attachment_request
    import capo_networkmanager.types.reject_attachment_response
    import capo_networkmanager.types.relationship
    import capo_networkmanager.types.remove_attachment_routing_policy_label_request
    import capo_networkmanager.types.remove_attachment_routing_policy_label_response
    import capo_networkmanager.types.resource_arn
    import capo_networkmanager.types.resource_name
    import capo_networkmanager.types.restore_core_network_policy_version_request
    import capo_networkmanager.types.restore_core_network_policy_version_response
    import capo_networkmanager.types.route_analysis_endpoint_options_specification
    import capo_networkmanager.types.route_state_list
    import capo_networkmanager.types.route_table_identifier
    import capo_networkmanager.types.route_type_list
    import capo_networkmanager.types.site
    import capo_networkmanager.types.site_id
    import capo_networkmanager.types.site_id_list
    import capo_networkmanager.types.sse_connect
    import capo_networkmanager.types.sse_connect_arn
    import capo_networkmanager.types.sse_connect_id
    import capo_networkmanager.types.sse_connect_route
    import capo_networkmanager.types.sse_connect_route_cidr_match_list
    import capo_networkmanager.types.sse_connect_route_destination_filter_map
    import capo_networkmanager.types.sse_connect_transit_gateway_attachment
    import capo_networkmanager.types.sse_connect_transit_gateway_attachment_id
    import capo_networkmanager.types.sse_license_model
    import capo_networkmanager.types.sse_region_name_list
    import capo_networkmanager.types.sse_vendor
    import capo_networkmanager.types.start_core_network_policy_dry_run_request
    import capo_networkmanager.types.start_core_network_policy_dry_run_response
    import capo_networkmanager.types.start_organization_service_access_update_request
    import capo_networkmanager.types.start_organization_service_access_update_response
    import capo_networkmanager.types.start_route_analysis_request
    import capo_networkmanager.types.start_route_analysis_response
    import capo_networkmanager.types.subnet_arn
    import capo_networkmanager.types.subnet_arn_list
    import capo_networkmanager.types.synthesized_json_core_network_policy_document
    import capo_networkmanager.types.synthesized_json_resource_policy_document
    import capo_networkmanager.types.tag_key_list
    import capo_networkmanager.types.tag_list
    import capo_networkmanager.types.tag_resource_request
    import capo_networkmanager.types.tag_resource_response
    import capo_networkmanager.types.transit_gateway_arn
    import capo_networkmanager.types.transit_gateway_arn_list
    import capo_networkmanager.types.transit_gateway_connect_peer_arn
    import capo_networkmanager.types.transit_gateway_connect_peer_arn_list
    import capo_networkmanager.types.transit_gateway_connect_peer_association
    import capo_networkmanager.types.transit_gateway_registration
    import capo_networkmanager.types.transit_gateway_route_table_arn
    import capo_networkmanager.types.untag_resource_request
    import capo_networkmanager.types.untag_resource_response
    import capo_networkmanager.types.update_attachment_nat_configuration_request
    import capo_networkmanager.types.update_attachment_nat_configuration_response
    import capo_networkmanager.types.update_connection_request
    import capo_networkmanager.types.update_connection_response
    import capo_networkmanager.types.update_context_store_request
    import capo_networkmanager.types.update_context_store_response
    import capo_networkmanager.types.update_core_network_request
    import capo_networkmanager.types.update_core_network_response
    import capo_networkmanager.types.update_device_request
    import capo_networkmanager.types.update_device_response
    import capo_networkmanager.types.update_direct_connect_gateway_attachment_request
    import capo_networkmanager.types.update_direct_connect_gateway_attachment_response
    import capo_networkmanager.types.update_global_network_request
    import capo_networkmanager.types.update_global_network_response
    import capo_networkmanager.types.update_link_request
    import capo_networkmanager.types.update_link_response
    import capo_networkmanager.types.update_network_resource_metadata_request
    import capo_networkmanager.types.update_network_resource_metadata_response
    import capo_networkmanager.types.update_network_scope_request
    import capo_networkmanager.types.update_network_scope_response
    import capo_networkmanager.types.update_site_request
    import capo_networkmanager.types.update_site_response
    import capo_networkmanager.types.update_sse_connect_request
    import capo_networkmanager.types.update_sse_connect_response
    import capo_networkmanager.types.update_vpc_attachment_request
    import capo_networkmanager.types.update_vpc_attachment_response
    import capo_networkmanager.types.vpc_arn
    import capo_networkmanager.types.vpc_options
    import capo_networkmanager.types.vpn_connection_arn


class AsyncNetworkManagerClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncNetworkManagerClient:
    """A client for the ``NetworkManager`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        region: The value of the ``AWS::Region`` endpoint parameter.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        credentials: AWS credentials for request signing.
        credentials_provider: Provider that resolves AWS credentials. Takes precedence over ``credentials``.
        anonymous: Send requests unsigned, without resolving credentials, even for operations that require authentication.
    """

    def __init__(
        self,
        http_handler: AsyncBaseHandler | None = None,
        operation_interceptors: Iterable[AsyncInterceptor[Any, Any]] | None = None,
        retry_max_attempts: int | None = None,
        retry_mode: Literal["standard", "adaptive"] | None = None,
        region: str | None = None,
        use_dual_stack: bool | None = None,
        use_fips: bool | None = None,
        endpoint: str | None = None,
        credentials: Credentials | None = None,
        credentials_provider: CredentialsProvider | None = None,
        anonymous: bool | None = None,
    ):
        client = AsyncClient(http_handler)
        # The handler the user gave us, or the default one for this environment.
        # The SDK middlewares wrap it below, and the credential resolvers borrow
        # it for their one-off calls.
        raw_handler = client.handler
        self._client = client.wrap_with_middleware(lambda next: AuthMiddleware(next))
        # One retry quota for all of this client's operations.
        self._retry_quota = RetryQuota()
        # One send-rate limiter too, used when retry_mode is adaptive.
        self._rate_limiter = RateLimiter()
        if credentials is not None and credentials_provider is not None:
            warnings.warn(
                "Both credentials and credentials_provider given; provider takes precedence"
            )
        resolved_credentials_provider: IdentityProvider[Credentials] | None = (
            credentials_provider
        )
        if resolved_credentials_provider is None and credentials is not None:
            resolved_credentials_provider = StaticAwsCredentialsProvider(credentials)
        if resolved_credentials_provider is None and credentials is None:
            resolved_credentials_provider = default_aws_credentials_chain(
                AsyncClient(raw_handler), region=region
            )
        self._config = AsyncNetworkManagerClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "region": region,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncNetworkManagerClientConfig = config_overrides or {}
        interceptors_: list[AsyncInterceptor[Any, Any]] = [
            *overrides.get(
                "operation_interceptors", self._config.get("operation_interceptors", [])
            ),
            aaws_config(),
        ]
        if operation_logging is not None:
            interceptors_.append(alog_operation(operation_logging))
        interceptors_.append(aretry())
        interceptors_.append(arate_limit())
        options_: AsyncOperationOptions = AsyncOperationOptions(
            client=self._client,
            retry_quota=self._retry_quota,
            rate_limiter=self._rate_limiter,
            retry_max_attempts=overrides.get(
                "retry_max_attempts", self._config.get("retry_max_attempts")
            ),
            retry_mode=overrides.get("retry_mode", self._config.get("retry_mode")),
            region=overrides.get("region", self._config.get("region")),
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def accept_attachment(
        self,
        *,
        attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> (
        "capo_networkmanager.types.accept_attachment_response.AcceptAttachmentResponse"
    ):
        """<p>Accepts a core network attachment request. </p> <p>Once the attachment request is accepted by a core network owner, the attachment is created and connected to a core network.</p>

        Args:
            attachment_id (str): <p>The ID of the attachment. </p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.accept_attachment_request.AcceptAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.accept_attachment_response.AcceptAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.accept_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.accept_attachment.async_accept_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AcceptAttachment")
        )
        input_: capo_networkmanager.types.accept_attachment_request.AcceptAttachmentRequest = {
            "attachment_id": attachment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_connect_peer(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        connect_peer_id: "capo_networkmanager.types.connect_peer_id.ConnectPeerId",
        device_id: "capo_networkmanager.types.device_id.DeviceId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        link_id: Optional["capo_networkmanager.types.link_id.LinkId"] = None,
    ) -> "capo_networkmanager.types.associate_connect_peer_response.AssociateConnectPeerResponse":
        """<p>Associates a core network Connect peer with a device and optionally, with a link. </p> <p>If you specify a link, it must be associated with the specified device. You can only associate core network Connect peers that have been created on a core network Connect attachment on a core network. </p>

        Args:
            global_network_id (str): <p>The ID of your global network.</p>
            connect_peer_id (str): <p>The ID of the Connect peer.</p>
            device_id (str): <p>The ID of the device.</p>
            link_id (str, optional): <p>The ID of the link.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.associate_connect_peer_request.AssociateConnectPeerRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.associate_connect_peer_response.AssociateConnectPeerResponse"
        ]:
            import capo_networkmanager._operations.network_manager.associate_connect_peer

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.associate_connect_peer.async_associate_connect_peer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateConnectPeer")
        )
        input_: capo_networkmanager.types.associate_connect_peer_request.AssociateConnectPeerRequest = {
            "global_network_id": global_network_id,
            "connect_peer_id": connect_peer_id,
            "device_id": device_id,
        }
        if link_id is not None:
            input_["link_id"] = link_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_context_store(
        self,
        *,
        context_store_id: "capo_networkmanager.types.context_store_id.ContextStoreId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        transit_gateway_arn: Optional[
            "capo_networkmanager.types.transit_gateway_arn.TransitGatewayArn"
        ] = None,
    ) -> "capo_networkmanager.types.associate_context_store_response.AssociateContextStoreResponse":
        """<p>Associates a transit gateway with a context store. The transit gateway must be registered with the global network of the context store, and can't be associated with more than one context store. The context store must be in the <code>AVAILABLE</code> state.</p> <p>The association is in the <code>ASSOCIATING</code> state when it's created, and changes to <code>ASSOCIATED</code> when it's complete.</p>

        Args:
            context_store_id (str): <p>The ID of the context store.</p>
            transit_gateway_arn (str, optional): <p>The Amazon Resource Name (ARN) of the transit gateway to associate with the context store.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.associate_context_store_request.AssociateContextStoreRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.associate_context_store_response.AssociateContextStoreResponse"
        ]:
            import capo_networkmanager._operations.network_manager.associate_context_store

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.associate_context_store.async_associate_context_store(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateContextStore")
        )
        input_: capo_networkmanager.types.associate_context_store_request.AssociateContextStoreRequest = {
            "context_store_id": context_store_id
        }
        if transit_gateway_arn is not None:
            input_["transit_gateway_arn"] = transit_gateway_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_customer_gateway(
        self,
        *,
        customer_gateway_arn: "capo_networkmanager.types.customer_gateway_arn.CustomerGatewayArn",
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        device_id: "capo_networkmanager.types.device_id.DeviceId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        link_id: Optional["capo_networkmanager.types.link_id.LinkId"] = None,
    ) -> "capo_networkmanager.types.associate_customer_gateway_response.AssociateCustomerGatewayResponse":
        """<p>Associates a customer gateway with a device and optionally, with a link. If you specify a link, it must be associated with the specified device. </p> <p>You can only associate customer gateways that are connected to a VPN attachment on a transit gateway or core network registered in your global network. When you register a transit gateway or core network, customer gateways that are connected to the transit gateway are automatically included in the global network. To list customer gateways that are connected to a transit gateway, use the <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeVpnConnections.html">DescribeVpnConnections</a> EC2 API and filter by <code>transit-gateway-id</code>.</p> <p>You cannot associate a customer gateway with more than one device and link. </p>

        Args:
            customer_gateway_arn (str): <p>The Amazon Resource Name (ARN) of the customer gateway.</p>
            global_network_id (str): <p>The ID of the global network.</p>
            device_id (str): <p>The ID of the device.</p>
            link_id (str, optional): <p>The ID of the link.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.associate_customer_gateway_request.AssociateCustomerGatewayRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.associate_customer_gateway_response.AssociateCustomerGatewayResponse"
        ]:
            import capo_networkmanager._operations.network_manager.associate_customer_gateway

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.associate_customer_gateway.async_associate_customer_gateway(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateCustomerGateway")
        )
        input_: capo_networkmanager.types.associate_customer_gateway_request.AssociateCustomerGatewayRequest = {
            "customer_gateway_arn": customer_gateway_arn,
            "global_network_id": global_network_id,
            "device_id": device_id,
        }
        if link_id is not None:
            input_["link_id"] = link_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_link(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        device_id: "capo_networkmanager.types.device_id.DeviceId",
        link_id: "capo_networkmanager.types.link_id.LinkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.associate_link_response.AssociateLinkResponse":
        """<p>Associates a link to a device. A device can be associated to multiple links and a link can be associated to multiple devices. The device and link must be in the same global network and the same site.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            device_id (str): <p>The ID of the device.</p>
            link_id (str): <p>The ID of the link.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.associate_link_request.AssociateLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.associate_link_response.AssociateLinkResponse"
        ]:
            import capo_networkmanager._operations.network_manager.associate_link

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.associate_link.async_associate_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateLink")
        )
        input_: capo_networkmanager.types.associate_link_request.AssociateLinkRequest = {
            "global_network_id": global_network_id,
            "device_id": device_id,
            "link_id": link_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_network_scope_principal(
        self,
        *,
        network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId",
        principal: "capo_networkmanager.types.principal.Principal",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.associate_network_scope_principal_response.AssociateNetworkScopePrincipalResponse":
        """<p>Associates an AWS account with a network scope as a principal. The network scope must be in the <code>AVAILABLE</code> state, and the account can't already be a principal of the network scope in any state. To associate a principal again, disassociate it and wait until <code>ListNetworkScopePrincipals</code> no longer returns it. The principal is returned in a transitional state. To track it, call <code>ListNetworkScopePrincipals</code>. An association becomes <code>ASSOCIATED</code> or <code>FAILED</code>. A disassociated principal is removed and is no longer returned.</p>

        Args:
            network_scope_id (str): <p>The ID of the network scope to associate the principal with.</p>
            principal (str): <p>The 12-digit ID of the AWS account to associate with the network scope.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Associating an account with a network scope

            >>> await client.associate_network_scope_principal(network_scope_id='network-scope-0123456789abcdef0', principal='444455556666')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.associate_network_scope_principal_request.AssociateNetworkScopePrincipalRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.associate_network_scope_principal_response.AssociateNetworkScopePrincipalResponse"
        ]:
            import capo_networkmanager._operations.network_manager.associate_network_scope_principal

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.associate_network_scope_principal.async_associate_network_scope_principal(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateNetworkScopePrincipal")
        )
        input_: capo_networkmanager.types.associate_network_scope_principal_request.AssociateNetworkScopePrincipalRequest = {
            "network_scope_id": network_scope_id,
            "principal": principal,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_transit_gateway_connect_peer(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        transit_gateway_connect_peer_arn: "capo_networkmanager.types.transit_gateway_connect_peer_arn.TransitGatewayConnectPeerArn",
        device_id: "capo_networkmanager.types.device_id.DeviceId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        link_id: Optional["capo_networkmanager.types.link_id.LinkId"] = None,
    ) -> "capo_networkmanager.types.associate_transit_gateway_connect_peer_response.AssociateTransitGatewayConnectPeerResponse":
        """<p>Associates a transit gateway Connect peer with a device, and optionally, with a link. If you specify a link, it must be associated with the specified device. </p> <p>You can only associate transit gateway Connect peers that have been created on a transit gateway that's registered in your global network.</p> <p>You cannot associate a transit gateway Connect peer with more than one device and link. </p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            transit_gateway_connect_peer_arn (str): <p>The Amazon Resource Name (ARN) of the Connect peer.</p>
            device_id (str): <p>The ID of the device.</p>
            link_id (str, optional): <p>The ID of the link.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.associate_transit_gateway_connect_peer_request.AssociateTransitGatewayConnectPeerRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.associate_transit_gateway_connect_peer_response.AssociateTransitGatewayConnectPeerResponse"
        ]:
            import capo_networkmanager._operations.network_manager.associate_transit_gateway_connect_peer

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.associate_transit_gateway_connect_peer.async_associate_transit_gateway_connect_peer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateTransitGatewayConnectPeer")
        )
        input_: capo_networkmanager.types.associate_transit_gateway_connect_peer_request.AssociateTransitGatewayConnectPeerRequest = {
            "global_network_id": global_network_id,
            "transit_gateway_connect_peer_arn": transit_gateway_connect_peer_arn,
            "device_id": device_id,
        }
        if link_id is not None:
            input_["link_id"] = link_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_connect_attachment(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        edge_location: "capo_networkmanager.types.external_region_code.ExternalRegionCode",
        transport_attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        options: "capo_networkmanager.types.connect_attachment_options.ConnectAttachmentOptions",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        routing_policy_label: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        nat_gateway_support: Optional[
            "capo_networkmanager.types.nat_gateway_support_value.NatGatewaySupportValue"
        ] = None,
        nat_gateway_rules: Optional[
            "capo_networkmanager.types.nat_rule_request_list.NatRuleRequestList"
        ] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.create_connect_attachment_response.CreateConnectAttachmentResponse":
        """<p>Creates a core network Connect attachment from a specified core network attachment. </p> <p>A core network Connect attachment is a GRE-based tunnel attachment that you can use to establish a connection between a core network and an appliance. A core network Connect attachment uses an existing VPC attachment as the underlying transport mechanism.</p>

        Args:
            core_network_id (str): <p>The ID of a core network where you want to create the attachment. </p>
            edge_location (str): <p>The Region where the edge is located.</p>
            transport_attachment_id (str): <p>The ID of the attachment between the two connections.</p>
            routing_policy_label (str, optional): <p>The routing policy label to apply to the Connect attachment for traffic routing decisions.</p>
            nat_gateway_support (capo_networkmanager.types.nat_gateway_support_value.NatGatewaySupportValue, optional): <p>Specifies whether to enable NAT gateway support on the Connect attachment. NAT is supported only on Connect attachments that use the GRE tunnel protocol. Tunnel-less Connect attachments aren't supported. To enable NAT gateway support, you must also specify at least one NAT rule. If you don't specify a value, NAT gateway support is disabled. Only the core network owner can configure NAT on an attachment.</p>
            nat_gateway_rules (list[capo_networkmanager.types.nat_rule_request.NatRuleRequest], optional): <p>The NAT rules for the Connect attachment, up to 50 rules.</p>
            options (capo_networkmanager.types.connect_attachment_options.ConnectAttachmentOptions): <p>Options for creating an attachment.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The list of key-value tags associated with the request.</p>
            client_token (str, optional): <p>The client token associated with the request.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_connect_attachment_request.CreateConnectAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_connect_attachment_response.CreateConnectAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_connect_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_connect_attachment.async_create_connect_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateConnectAttachment")
        )
        input_: capo_networkmanager.types.create_connect_attachment_request.CreateConnectAttachmentRequest = {
            "core_network_id": core_network_id,
            "edge_location": edge_location,
            "transport_attachment_id": transport_attachment_id,
            "options": options,
        }
        if routing_policy_label is not None:
            input_["routing_policy_label"] = routing_policy_label
        if nat_gateway_support is not None:
            input_["nat_gateway_support"] = nat_gateway_support
        if nat_gateway_rules is not None:
            input_["nat_gateway_rules"] = nat_gateway_rules
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_connection(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        device_id: "capo_networkmanager.types.device_id.DeviceId",
        connected_device_id: "capo_networkmanager.types.device_id.DeviceId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        link_id: Optional["capo_networkmanager.types.link_id.LinkId"] = None,
        connected_link_id: Optional["capo_networkmanager.types.link_id.LinkId"] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
    ) -> (
        "capo_networkmanager.types.create_connection_response.CreateConnectionResponse"
    ):
        """<p>Creates a connection between two devices. The devices can be a physical or virtual appliance that connects to a third-party appliance in a VPC, or a physical appliance that connects to another physical appliance in an on-premises network.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            device_id (str): <p>The ID of the first device in the connection.</p>
            connected_device_id (str): <p>The ID of the second device in the connection.</p>
            link_id (str, optional): <p>The ID of the link for the first device.</p>
            connected_link_id (str, optional): <p>The ID of the link for the second device.</p>
            description (str, optional): <p>A description of the connection.</p> <p>Length Constraints: Maximum length of 256 characters.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The tags to apply to the resource during creation.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_connection_request.CreateConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_connection_response.CreateConnectionResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_connection

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_connection.async_create_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateConnection")
        )
        input_: capo_networkmanager.types.create_connection_request.CreateConnectionRequest = {
            "global_network_id": global_network_id,
            "device_id": device_id,
            "connected_device_id": connected_device_id,
        }
        if link_id is not None:
            input_["link_id"] = link_id
        if connected_link_id is not None:
            input_["connected_link_id"] = connected_link_id
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_connect_peer(
        self,
        *,
        connect_attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        peer_address: "capo_networkmanager.types.ip_address.IPAddress",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        core_network_address: Optional[
            "capo_networkmanager.types.ip_address.IPAddress"
        ] = None,
        bgp_options: Optional[
            "capo_networkmanager.types.bgp_options.BgpOptions"
        ] = None,
        inside_cidr_blocks: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
        subnet_arn: Optional["capo_networkmanager.types.subnet_arn.SubnetArn"] = None,
    ) -> "capo_networkmanager.types.create_connect_peer_response.CreateConnectPeerResponse":
        """<p>Creates a core network Connect peer for a specified core network connect attachment between a core network and an appliance. The peer address and transit gateway address must be the same IP address family (IPv4 or IPv6).</p>

        Args:
            connect_attachment_id (str): <p>The ID of the connection attachment.</p>
            core_network_address (str, optional): <p>A Connect peer core network address. This only applies only when the protocol is <code>GRE</code>.</p>
            peer_address (str): <p>The Connect peer address.</p>
            bgp_options (capo_networkmanager.types.bgp_options.BgpOptions, optional): <p>The Connect peer BGP options. This only applies only when the protocol is <code>GRE</code>.</p>
            inside_cidr_blocks (list[str], optional): <p>The inside IP addresses used for BGP peering.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The tags associated with the peer request.</p>
            client_token (str, optional): <p>The client token associated with the request.</p>
            subnet_arn (str, optional): <p>The subnet ARN for the Connect peer. This only applies only when the protocol is NO_ENCAP.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_connect_peer_request.CreateConnectPeerRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_connect_peer_response.CreateConnectPeerResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_connect_peer

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_connect_peer.async_create_connect_peer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateConnectPeer")
        )
        input_: capo_networkmanager.types.create_connect_peer_request.CreateConnectPeerRequest = {
            "connect_attachment_id": connect_attachment_id,
            "peer_address": peer_address,
        }
        if core_network_address is not None:
            input_["core_network_address"] = core_network_address
        if bgp_options is not None:
            input_["bgp_options"] = bgp_options
        if inside_cidr_blocks is not None:
            input_["inside_cidr_blocks"] = inside_cidr_blocks
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if subnet_arn is not None:
            input_["subnet_arn"] = subnet_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_context_store(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.create_context_store_response.CreateContextStoreResponse":
        """<p>Creates a context store in a global network. A context store maintains context entries, such as security groups, subnets, and attachments, for the resources connected to the transit gateways that you associate with it.</p> <p>The context store is in the <code>PENDING</code> state when it's created, and changes to <code>AVAILABLE</code> when it's ready to use.</p>

        Args:
            global_network_id (str): <p>The ID of the global network to create the context store in.</p>
            description (str, optional): <p>A description of the context store.</p> <p>Constraints: Maximum length of 256 characters. Only printable ASCII characters are allowed.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The tags to apply to the context store during creation.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_context_store_request.CreateContextStoreRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_context_store_response.CreateContextStoreResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_context_store

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_context_store.async_create_context_store(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateContextStore")
        )
        input_: capo_networkmanager.types.create_context_store_request.CreateContextStoreRequest = {
            "global_network_id": global_network_id
        }
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_core_network(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
        policy_document: Optional[
            "capo_networkmanager.types.core_network_policy_document.CoreNetworkPolicyDocument"
        ] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.create_core_network_response.CreateCoreNetworkResponse":
        """<p>Creates a core network as part of your global network, and optionally, with a core network policy.</p>

        Args:
            global_network_id (str): <p>The ID of the global network that a core network will be a part of. </p>
            description (str, optional): <p>The description of a core network.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>Key-value tags associated with a core network request.</p>
            policy_document (str, optional): <p>The policy document for creating a core network.</p>
            client_token (str, optional): <p>The client token associated with a core network request.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.core_network_policy_exception.CoreNetworkPolicyException: <p>Describes a core network policy exception.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_core_network_request.CreateCoreNetworkRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_core_network_response.CreateCoreNetworkResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_core_network

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_core_network.async_create_core_network(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateCoreNetwork")
        )
        input_: capo_networkmanager.types.create_core_network_request.CreateCoreNetworkRequest = {
            "global_network_id": global_network_id
        }
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags
        if policy_document is not None:
            input_["policy_document"] = policy_document
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_core_network_prefix_list_association(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        prefix_list_arn: "capo_networkmanager.types.prefix_list_arn.PrefixListArn",
        prefix_list_alias: "capo_networkmanager.types.constrained_string.ConstrainedString",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.create_core_network_prefix_list_association_response.CreateCoreNetworkPrefixListAssociationResponse":
        """<p>Creates an association between a core network and a prefix list for routing control.</p>

        Args:
            core_network_id (str): <p>The ID of the core network to associate with the prefix list.</p>
            prefix_list_arn (str): <p>The ARN of the prefix list to associate with the core network.</p>
            prefix_list_alias (str): <p>An optional alias for the prefix list association.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_core_network_prefix_list_association_request.CreateCoreNetworkPrefixListAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_core_network_prefix_list_association_response.CreateCoreNetworkPrefixListAssociationResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_core_network_prefix_list_association

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_core_network_prefix_list_association.async_create_core_network_prefix_list_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateCoreNetworkPrefixListAssociation")
        )
        input_: capo_networkmanager.types.create_core_network_prefix_list_association_request.CreateCoreNetworkPrefixListAssociationRequest = {
            "core_network_id": core_network_id,
            "prefix_list_arn": prefix_list_arn,
            "prefix_list_alias": prefix_list_alias,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_device(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        aws_location: Optional[
            "capo_networkmanager.types.aws_location.AWSLocation"
        ] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        type: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        vendor: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        model: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        serial_number: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        location: Optional["capo_networkmanager.types.location.Location"] = None,
        site_id: Optional["capo_networkmanager.types.site_id.SiteId"] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
    ) -> "capo_networkmanager.types.create_device_response.CreateDeviceResponse":
        """<p>Creates a new device in a global network. If you specify both a site ID and a location, the location of the site is used for visualization in the Network Manager console.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            aws_location (capo_networkmanager.types.aws_location.AWSLocation, optional): <p>The Amazon Web Services location of the device, if applicable. For an on-premises device, you can omit this parameter.</p>
            description (str, optional): <p>A description of the device.</p> <p>Constraints: Maximum length of 256 characters.</p>
            type (str, optional): <p>The type of the device.</p>
            vendor (str, optional): <p>The vendor of the device.</p> <p>Constraints: Maximum length of 128 characters.</p>
            model (str, optional): <p>The model of the device.</p> <p>Constraints: Maximum length of 128 characters.</p>
            serial_number (str, optional): <p>The serial number of the device.</p> <p>Constraints: Maximum length of 128 characters.</p>
            location (capo_networkmanager.types.location.Location, optional): <p>The location of the device.</p>
            site_id (str, optional): <p>The ID of the site.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The tags to apply to the resource during creation.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_device_request.CreateDeviceRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_device_response.CreateDeviceResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_device

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_device.async_create_device(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_networkmanager.types.create_device_request.CreateDeviceRequest",
        ) -> dict[str, Any]:
            import capo_networkmanager.types.create_device_request

            return capo_networkmanager.types.create_device_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_networkmanager.types.create_device_response.CreateDeviceResponse",
        ) -> dict[str, Any]:
            import capo_networkmanager.types.create_device_response

            return capo_networkmanager.types.create_device_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateDevice", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_networkmanager.types.create_device_request.CreateDeviceRequest = {
            "global_network_id": global_network_id
        }
        if aws_location is not None:
            input_["aws_location"] = aws_location
        if description is not None:
            input_["description"] = description
        if type is not None:
            input_["type"] = type
        if vendor is not None:
            input_["vendor"] = vendor
        if model is not None:
            input_["model"] = model
        if serial_number is not None:
            input_["serial_number"] = serial_number
        if location is not None:
            input_["location"] = location
        if site_id is not None:
            input_["site_id"] = site_id
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_direct_connect_gateway_attachment(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        direct_connect_gateway_arn: "capo_networkmanager.types.direct_connect_gateway_arn.DirectConnectGatewayArn",
        edge_locations: "capo_networkmanager.types.external_region_code_list.ExternalRegionCodeList",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        routing_policy_label: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        nat_gateway_support: Optional[
            "capo_networkmanager.types.nat_gateway_support_value.NatGatewaySupportValue"
        ] = None,
        nat_system_route_support: Optional[
            "capo_networkmanager.types.boxed_boolean.BoxedBoolean"
        ] = None,
        nat_gateway_rules: Optional[
            "capo_networkmanager.types.nat_rule_request_list.NatRuleRequestList"
        ] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.create_direct_connect_gateway_attachment_response.CreateDirectConnectGatewayAttachmentResponse":
        """<p>Creates an Amazon Web Services Direct Connect gateway attachment </p>

        Args:
            core_network_id (str): <p>The ID of the Cloud WAN core network that the Direct Connect gateway attachment should be attached to.</p>
            direct_connect_gateway_arn (str): <p>The ARN of the Direct Connect gateway attachment.</p>
            routing_policy_label (str, optional): <p>The routing policy label to apply to the Direct Connect Gateway attachment for traffic routing decisions.</p>
            edge_locations (list[str]): <p>One or more core network edge locations that the Direct Connect gateway attachment is associated with. </p>
            nat_gateway_support (capo_networkmanager.types.nat_gateway_support_value.NatGatewaySupportValue, optional): <p>Specifies whether to enable NAT gateway support on the Direct Connect gateway attachment. To enable NAT gateway support, you must also specify at least one NAT rule. If you don't specify a value, NAT gateway support is disabled. Only the core network owner can configure NAT on an attachment.</p>
            nat_system_route_support (bool, optional): <p>Specifies whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules. System routes have a route type of <code>SYSTEM</code>. NAT is applied to traffic whether or not this option is enabled. The default is <code>true</code>.</p>
            nat_gateway_rules (list[capo_networkmanager.types.nat_rule_request.NatRuleRequest], optional): <p>The NAT rules for the Direct Connect gateway attachment, up to 50 rules.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The key value tags to apply to the Direct Connect gateway attachment during creation.</p>
            client_token (str, optional): <p>client token</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_direct_connect_gateway_attachment_request.CreateDirectConnectGatewayAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_direct_connect_gateway_attachment_response.CreateDirectConnectGatewayAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_direct_connect_gateway_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_direct_connect_gateway_attachment.async_create_direct_connect_gateway_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateDirectConnectGatewayAttachment")
        )
        input_: capo_networkmanager.types.create_direct_connect_gateway_attachment_request.CreateDirectConnectGatewayAttachmentRequest = {
            "core_network_id": core_network_id,
            "direct_connect_gateway_arn": direct_connect_gateway_arn,
            "edge_locations": edge_locations,
        }
        if routing_policy_label is not None:
            input_["routing_policy_label"] = routing_policy_label
        if nat_gateway_support is not None:
            input_["nat_gateway_support"] = nat_gateway_support
        if nat_system_route_support is not None:
            input_["nat_system_route_support"] = nat_system_route_support
        if nat_gateway_rules is not None:
            input_["nat_gateway_rules"] = nat_gateway_rules
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_global_network(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
    ) -> "capo_networkmanager.types.create_global_network_response.CreateGlobalNetworkResponse":
        """<p>Creates a new, empty global network.</p>

        Args:
            description (str, optional): <p>A description of the global network.</p> <p>Constraints: Maximum length of 256 characters.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The tags to apply to the resource during creation.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_global_network_request.CreateGlobalNetworkRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_global_network_response.CreateGlobalNetworkResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_global_network

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_global_network.async_create_global_network(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateGlobalNetwork")
        )
        input_: capo_networkmanager.types.create_global_network_request.CreateGlobalNetworkRequest = {}
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_link(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        bandwidth: "capo_networkmanager.types.bandwidth.Bandwidth",
        site_id: "capo_networkmanager.types.site_id.SiteId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        type: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        provider: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
    ) -> "capo_networkmanager.types.create_link_response.CreateLinkResponse":
        r"""<p>Creates a new link for a specified site.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            description (str, optional): <p>A description of the link.</p> <p>Constraints: Maximum length of 256 characters.</p>
            type (str, optional): <p>The type of the link.</p> <p>Constraints: Maximum length of 128 characters. Cannot include the following characters: | \ ^</p>
            bandwidth (capo_networkmanager.types.bandwidth.Bandwidth): <p> The upload speed and download speed in Mbps. </p>
            provider (str, optional): <p>The provider of the link.</p> <p>Constraints: Maximum length of 128 characters. Cannot include the following characters: | \ ^</p>
            site_id (str): <p>The ID of the site.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The tags to apply to the resource during creation.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_link_request.CreateLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_link_response.CreateLinkResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_link

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_link.async_create_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateLink")
        )
        input_: capo_networkmanager.types.create_link_request.CreateLinkRequest = {
            "global_network_id": global_network_id,
            "bandwidth": bandwidth,
            "site_id": site_id,
        }
        if description is not None:
            input_["description"] = description
        if type is not None:
            input_["type"] = type
        if provider is not None:
            input_["provider"] = provider
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_network_scope(
        self,
        *,
        name: "capo_networkmanager.types.resource_name.ResourceName",
        access_mode: "capo_networkmanager.types.network_scope_access_mode.NetworkScopeAccessMode",
        network_scope_regions: "capo_networkmanager.types.network_scope_region_list.NetworkScopeRegionList",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.create_network_scope_response.CreateNetworkScopeResponse":
        """<p>Creates a network scope for AWS Ops Agent for networking. A network scope defines the AWS accounts and Regions that AWS Ops Agent for networking analyzes.</p> <p>The network scope starts in the <code>PENDING</code> state and moves to <code>AVAILABLE</code> when it's ready, or to <code>FAILED</code> if a prerequisite is missing. To associate accounts with it, call <code>AssociateNetworkScopePrincipal</code>.</p>

        Args:
            name (str): <p>The name of the network scope. The name can be up to 128 characters long and can contain letters, numbers, and spaces, as well as the following characters: . _ : / + = @ -</p>
            access_mode (capo_networkmanager.types.network_scope_access_mode.NetworkScopeAccessMode): <p>How the network scope admits principals. Each principal must be the ID of an AWS account that has the AWS Network Manager service-linked role. With <code>ACCOUNTS</code>, the account can be any AWS account. With <code>ORGANIZATIONS</code>, the account that owns the network scope must be the management account or a delegated administrator for AWS Network Manager in its organization, and each principal must be an active member account of that organization. A delegated administrator can't add the management account. You choose the access mode when you create the network scope, and you can't change it.</p>
            network_scope_regions (list[str]): <p>The AWS Regions that the network scope covers. Each Region must be one where AWS Ops Agent for networking is available and can appear only once.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The tags to apply to the resource during creation.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry within 8 hours with the same client token and the same parameters, the operation returns the network scope that the first request created. If that network scope no longer exists, the operation returns <code>ConflictException</code>, and you need a new client token. If you reuse a client token with different parameters, the operation returns <code>ValidationException</code>. If you don't specify a client token, the AWS SDK generates one.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Creating a network scope

            >>> await client.create_network_scope(name='production-network', access_mode='ACCOUNTS', network_scope_regions=['us-east-1', 'us-west-2'], client_token='a1b2c3d4-5678-90ab-cdef-EXAMPLE11111')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_network_scope_request.CreateNetworkScopeRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_network_scope_response.CreateNetworkScopeResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_network_scope

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_network_scope.async_create_network_scope(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateNetworkScope")
        )
        input_: capo_networkmanager.types.create_network_scope_request.CreateNetworkScopeRequest = {
            "name": name,
            "access_mode": access_mode,
            "network_scope_regions": network_scope_regions,
        }
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_site(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        location: Optional["capo_networkmanager.types.location.Location"] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
    ) -> "capo_networkmanager.types.create_site_response.CreateSiteResponse":
        """<p>Creates a new site in a global network.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            description (str, optional): <p>A description of your site.</p> <p>Constraints: Maximum length of 256 characters.</p>
            location (capo_networkmanager.types.location.Location, optional): <p>The site location. This information is used for visualization in the Network Manager console. If you specify the address, the latitude and longitude are automatically calculated.</p> <ul> <li> <p> <code>Address</code>: The physical address of the site.</p> </li> <li> <p> <code>Latitude</code>: The latitude of the site. </p> </li> <li> <p> <code>Longitude</code>: The longitude of the site.</p> </li> </ul>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The tags to apply to the resource during creation.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_site_request.CreateSiteRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_site_response.CreateSiteResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_site

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_site.async_create_site(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_networkmanager.types.create_site_request.CreateSiteRequest",
        ) -> dict[str, Any]:
            import capo_networkmanager.types.create_site_request

            return capo_networkmanager.types.create_site_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_networkmanager.types.create_site_response.CreateSiteResponse",
        ) -> dict[str, Any]:
            import capo_networkmanager.types.create_site_response

            return capo_networkmanager.types.create_site_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateSite", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_networkmanager.types.create_site_request.CreateSiteRequest = {
            "global_network_id": global_network_id
        }
        if description is not None:
            input_["description"] = description
        if location is not None:
            input_["location"] = location
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_site_to_site_vpn_attachment(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        vpn_connection_arn: "capo_networkmanager.types.vpn_connection_arn.VpnConnectionArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        routing_policy_label: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        nat_gateway_support: Optional[
            "capo_networkmanager.types.nat_gateway_support_value.NatGatewaySupportValue"
        ] = None,
        nat_system_route_support: Optional[
            "capo_networkmanager.types.boxed_boolean.BoxedBoolean"
        ] = None,
        nat_gateway_rules: Optional[
            "capo_networkmanager.types.nat_rule_request_list.NatRuleRequestList"
        ] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.create_site_to_site_vpn_attachment_response.CreateSiteToSiteVpnAttachmentResponse":
        """<p>Creates an Amazon Web Services site-to-site VPN attachment on an edge location of a core network.</p>

        Args:
            core_network_id (str): <p>The ID of a core network where you're creating a site-to-site VPN attachment.</p>
            vpn_connection_arn (str): <p>The ARN identifying the VPN attachment.</p>
            routing_policy_label (str, optional): <p>The routing policy label to apply to the Site-to-Site VPN attachment for traffic routing decisions.</p>
            nat_gateway_support (capo_networkmanager.types.nat_gateway_support_value.NatGatewaySupportValue, optional): <p>Specifies whether to enable NAT gateway support on the Site-to-Site VPN attachment. To enable NAT gateway support, you must also specify at least one NAT rule. If you don't specify a value, NAT gateway support is disabled. Only the core network owner can configure NAT on an attachment.</p>
            nat_system_route_support (bool, optional): <p>Specifies whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules. System routes have a route type of <code>SYSTEM</code>. NAT is applied to traffic whether or not this option is enabled. The default is <code>true</code> for VPN connections that use BGP and <code>false</code> for VPN connections that use static routing. If the VPN connection uses static routing, you must specify <code>false</code> or omit this parameter.</p>
            nat_gateway_rules (list[capo_networkmanager.types.nat_rule_request.NatRuleRequest], optional): <p>The NAT rules for the Site-to-Site VPN attachment, up to 50 rules.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The tags associated with the request.</p>
            client_token (str, optional): <p>The client token associated with the request.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_site_to_site_vpn_attachment_request.CreateSiteToSiteVpnAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_site_to_site_vpn_attachment_response.CreateSiteToSiteVpnAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_site_to_site_vpn_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_site_to_site_vpn_attachment.async_create_site_to_site_vpn_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateSiteToSiteVpnAttachment")
        )
        input_: capo_networkmanager.types.create_site_to_site_vpn_attachment_request.CreateSiteToSiteVpnAttachmentRequest = {
            "core_network_id": core_network_id,
            "vpn_connection_arn": vpn_connection_arn,
        }
        if routing_policy_label is not None:
            input_["routing_policy_label"] = routing_policy_label
        if nat_gateway_support is not None:
            input_["nat_gateway_support"] = nat_gateway_support
        if nat_system_route_support is not None:
            input_["nat_system_route_support"] = nat_system_route_support
        if nat_gateway_rules is not None:
            input_["nat_gateway_rules"] = nat_gateway_rules
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_sse_connect(
        self,
        *,
        sse_regions: "capo_networkmanager.types.sse_region_name_list.SseRegionNameList",
        sse_vendor: "capo_networkmanager.types.sse_vendor.SseVendor",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        sse_license_model: Optional[
            "capo_networkmanager.types.sse_license_model.SseLicenseModel"
        ] = None,
        dry_run: Optional["capo_networkmanager.types.boolean.Boolean"] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> (
        "capo_networkmanager.types.create_sse_connect_response.CreateSseConnectResponse"
    ):
        """<p>Creates an Amazon VPC SSE connect (SSE connect). An SSE connect sends traffic from your Amazon Web Services Transit Gateway or Amazon Web Services Cloud WAN network through a third-party Security Service Edge (SSE) provider for inspection, policy enforcement, and internet egress.</p> <p>You can create one SSE connect for each SSE provider in your account. The SSE provider must be available in each Amazon Web Services Region that you specify. To find these Regions, use <a>ListSSERegions</a>.</p>

        Args:
            description (str, optional): <p>A description of the SSE connect.</p>
            sse_regions (list[str]): <p>The Regions where the SSE connect peers with the SSE provider. You must specify at least two Regions, and the SSE provider must be available in each Region.</p>
            sse_vendor (str): <p>The SSE provider to connect to. You can't change the SSE provider after you create the SSE connect.</p>
            sse_license_model (capo_networkmanager.types.sse_license_model.SseLicenseModel, optional): <p>How you subscribe to the SSE provider. Valid values:</p> <ul> <li> <p> <code>BRING_YOUR_OWN_LICENSE</code> – You have an agreement directly with the SSE provider. This is the default.</p> </li> <li> <p> <code>AWS_MARKETPLACE</code> – You subscribed to the SSE provider through Amazon Web Services Marketplace.</p> </li> </ul>
            dry_run (bool, optional): <p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>AccessDeniedException</code>.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The tags to apply to the SSE connect.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the operation returns the result of the original request instead of creating another resource.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.dry_run_operation.DryRunOperation: <p>You have the required permissions. You specified the <code>DryRun</code> parameter, so the request didn't run.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To create an SSE connect
            The following example creates an SSE connect to an SSE provider in aa-example-1 and aa-example-2.

            >>> await client.create_sse_connect(description='Branch internet egress', sse_regions=['aa-example-1', 'aa-example-2'], sse_vendor='PALO_ALTO', sse_license_model='BRING_YOUR_OWN_LICENSE', tags=[{'Key': 'Name', 'Value': 'branch-egress'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_sse_connect_request.CreateSseConnectRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_sse_connect_response.CreateSseConnectResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_sse_connect

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_sse_connect.async_create_sse_connect(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateSseConnect")
        )
        input_: capo_networkmanager.types.create_sse_connect_request.CreateSseConnectRequest = {
            "sse_regions": sse_regions,
            "sse_vendor": sse_vendor,
        }
        if description is not None:
            input_["description"] = description
        if sse_license_model is not None:
            input_["sse_license_model"] = sse_license_model
        if dry_run is not None:
            input_["dry_run"] = dry_run
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_sse_connect_attachment(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        sse_connect_arn: "capo_networkmanager.types.sse_connect_arn.SseConnectArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.create_sse_connect_attachment_response.CreateSseConnectAttachmentResponse":
        """<p>Creates an attachment between an SSE connect and a Cloud WAN core network. A core network uses a single attachment to an SSE connect for all Regions, so you don't specify an edge location. The SSE connect must be in the <code>AVAILABLE</code> state.</p> <p>The attachment propagates default routes (<code>0.0.0.0/0</code> and <code>::/0</code>) toward your core network. To send traffic to the SSE provider, place the attachment in a network function group and use a <code>send-to</code> segment action in your core network policy.</p>

        Args:
            core_network_id (str): <p>The ID of the core network to attach to the SSE connect.</p>
            sse_connect_arn (str): <p>The ARN of the SSE connect.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The tags to apply to the attachment.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the operation returns the result of the original request instead of creating another resource.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To attach a core network to an SSE connect
            The following example creates an attachment between an SSE connect and a Cloud WAN core network.

            >>> await client.create_sse_connect_attachment(core_network_id='core-network-1234567890abcdef0', sse_connect_arn='arn:aws:networkmanager::111122223333:sse-connect/sse-connect-1234567890abcdef0')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_sse_connect_attachment_request.CreateSseConnectAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_sse_connect_attachment_response.CreateSseConnectAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_sse_connect_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_sse_connect_attachment.async_create_sse_connect_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateSseConnectAttachment")
        )
        input_: capo_networkmanager.types.create_sse_connect_attachment_request.CreateSseConnectAttachmentRequest = {
            "core_network_id": core_network_id,
            "sse_connect_arn": sse_connect_arn,
        }
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_sse_connect_transit_gateway_attachment(
        self,
        *,
        sse_connect_id: "capo_networkmanager.types.sse_connect_id.SseConnectId",
        transit_gateway_arn: "capo_networkmanager.types.transit_gateway_arn.TransitGatewayArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        dry_run: Optional["capo_networkmanager.types.boolean.Boolean"] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.create_sse_connect_transit_gateway_attachment_response.CreateSseConnectTransitGatewayAttachmentResponse":
        """<p>Creates an attachment between an SSE connect and a transit gateway. The attachment is in the Region of the transit gateway, which doesn't need to be one of the Regions of the SSE connect. The SSE connect must be in the <code>AVAILABLE</code> state.</p> <p>If another account owns the transit gateway, the attachment is in the <code>PENDING_ATTACHMENT_ACCEPTANCE</code> state until the transit gateway owner accepts it. You can't change the transit gateway of an attachment.</p>

        Args:
            sse_connect_id (str): <p>The ID of the SSE connect.</p>
            transit_gateway_arn (str): <p>The ARN of the transit gateway to attach.</p>
            dry_run (bool, optional): <p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>AccessDeniedException</code>.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The tags to apply to the attachment.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the operation returns the result of the original request instead of creating another resource.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.dry_run_operation.DryRunOperation: <p>You have the required permissions. You specified the <code>DryRun</code> parameter, so the request didn't run.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To attach a transit gateway to an SSE connect
            The following example creates an attachment between an SSE connect and a transit gateway in aa-example-1.

            >>> await client.create_sse_connect_transit_gateway_attachment(sse_connect_id='sse-connect-1234567890abcdef0', transit_gateway_arn='arn:aws:ec2:aa-example-1:111122223333:transit-gateway/tgw-1234567890abcdef0')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_sse_connect_transit_gateway_attachment_request.CreateSseConnectTransitGatewayAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_sse_connect_transit_gateway_attachment_response.CreateSseConnectTransitGatewayAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_sse_connect_transit_gateway_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_sse_connect_transit_gateway_attachment.async_create_sse_connect_transit_gateway_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateSseConnectTransitGatewayAttachment"),
        )
        input_: capo_networkmanager.types.create_sse_connect_transit_gateway_attachment_request.CreateSseConnectTransitGatewayAttachmentRequest = {
            "sse_connect_id": sse_connect_id,
            "transit_gateway_arn": transit_gateway_arn,
        }
        if dry_run is not None:
            input_["dry_run"] = dry_run
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_transit_gateway_peering(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        transit_gateway_arn: "capo_networkmanager.types.transit_gateway_arn.TransitGatewayArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.create_transit_gateway_peering_response.CreateTransitGatewayPeeringResponse":
        """<p>Creates a transit gateway peering connection.</p>

        Args:
            core_network_id (str): <p>The ID of a core network.</p>
            transit_gateway_arn (str): <p>The ARN of the transit gateway for the peering request.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The list of key-value tags associated with the request.</p>
            client_token (str, optional): <p>The client token associated with the request.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_transit_gateway_peering_request.CreateTransitGatewayPeeringRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_transit_gateway_peering_response.CreateTransitGatewayPeeringResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_transit_gateway_peering

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_transit_gateway_peering.async_create_transit_gateway_peering(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateTransitGatewayPeering")
        )
        input_: capo_networkmanager.types.create_transit_gateway_peering_request.CreateTransitGatewayPeeringRequest = {
            "core_network_id": core_network_id,
            "transit_gateway_arn": transit_gateway_arn,
        }
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_transit_gateway_route_table_attachment(
        self,
        *,
        peering_id: "capo_networkmanager.types.peering_id.PeeringId",
        transit_gateway_route_table_arn: "capo_networkmanager.types.transit_gateway_route_table_arn.TransitGatewayRouteTableArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        routing_policy_label: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.create_transit_gateway_route_table_attachment_response.CreateTransitGatewayRouteTableAttachmentResponse":
        """<p>Creates a transit gateway route table attachment.</p>

        Args:
            peering_id (str): <p>The ID of the peer for the </p>
            transit_gateway_route_table_arn (str): <p>The ARN of the transit gateway route table for the attachment request. For example, <code>"TransitGatewayRouteTableArn": "arn:aws:ec2:us-west-2:123456789012:transit-gateway-route-table/tgw-rtb-9876543210123456"</code>.</p>
            routing_policy_label (str, optional): <p>The routing policy label to apply to the Transit Gateway route table attachment for traffic routing decisions.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The list of key-value tags associated with the request.</p>
            client_token (str, optional): <p>The client token associated with the request.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_transit_gateway_route_table_attachment_request.CreateTransitGatewayRouteTableAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_transit_gateway_route_table_attachment_response.CreateTransitGatewayRouteTableAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_transit_gateway_route_table_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_transit_gateway_route_table_attachment.async_create_transit_gateway_route_table_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateTransitGatewayRouteTableAttachment"),
        )
        input_: capo_networkmanager.types.create_transit_gateway_route_table_attachment_request.CreateTransitGatewayRouteTableAttachmentRequest = {
            "peering_id": peering_id,
            "transit_gateway_route_table_arn": transit_gateway_route_table_arn,
        }
        if routing_policy_label is not None:
            input_["routing_policy_label"] = routing_policy_label
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_vpc_attachment(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        vpc_arn: "capo_networkmanager.types.vpc_arn.VpcArn",
        subnet_arns: "capo_networkmanager.types.subnet_arn_list.SubnetArnList",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        options: Optional["capo_networkmanager.types.vpc_options.VpcOptions"] = None,
        routing_policy_label: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        nat_gateway_support: Optional[
            "capo_networkmanager.types.nat_gateway_support_value.NatGatewaySupportValue"
        ] = None,
        nat_gateway_rules: Optional[
            "capo_networkmanager.types.nat_rule_request_list.NatRuleRequestList"
        ] = None,
        tags: Optional["capo_networkmanager.types.tag_list.TagList"] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.create_vpc_attachment_response.CreateVpcAttachmentResponse":
        """<p>Creates a VPC attachment on an edge location of a core network.</p>

        Args:
            core_network_id (str): <p>The ID of a core network for the VPC attachment.</p>
            vpc_arn (str): <p>The ARN of the VPC.</p>
            subnet_arns (list[str]): <p>The subnet ARN of the VPC attachment.</p>
            options (capo_networkmanager.types.vpc_options.VpcOptions, optional): <p>Options for the VPC attachment.</p>
            routing_policy_label (str, optional): <p>The routing policy label to apply to the VPC attachment for traffic routing decisions.</p>
            nat_gateway_support (capo_networkmanager.types.nat_gateway_support_value.NatGatewaySupportValue, optional): <p>Specifies whether to enable NAT gateway support on the VPC attachment. To enable NAT gateway support, you must also specify at least one NAT rule. If you don't specify a value, NAT gateway support is disabled. Only the core network owner can configure NAT on an attachment.</p>
            nat_gateway_rules (list[capo_networkmanager.types.nat_rule_request.NatRuleRequest], optional): <p>The NAT rules for the VPC attachment, up to 50 rules.</p>
            tags (list[capo_networkmanager.types.tag.Tag], optional): <p>The key-value tags associated with the request.</p>
            client_token (str, optional): <p>The client token associated with the request.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.create_vpc_attachment_request.CreateVpcAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.create_vpc_attachment_response.CreateVpcAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.create_vpc_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.create_vpc_attachment.async_create_vpc_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateVpcAttachment")
        )
        input_: capo_networkmanager.types.create_vpc_attachment_request.CreateVpcAttachmentRequest = {
            "core_network_id": core_network_id,
            "vpc_arn": vpc_arn,
            "subnet_arns": subnet_arns,
        }
        if options is not None:
            input_["options"] = options
        if routing_policy_label is not None:
            input_["routing_policy_label"] = routing_policy_label
        if nat_gateway_support is not None:
            input_["nat_gateway_support"] = nat_gateway_support
        if nat_gateway_rules is not None:
            input_["nat_gateway_rules"] = nat_gateway_rules
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_attachment(
        self,
        *,
        attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> (
        "capo_networkmanager.types.delete_attachment_response.DeleteAttachmentResponse"
    ):
        """<p>Deletes an attachment. Supports all attachment types.</p>

        Args:
            attachment_id (str): <p>The ID of the attachment to delete.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_attachment_request.DeleteAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_attachment_response.DeleteAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_attachment.async_delete_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAttachment")
        )
        input_: capo_networkmanager.types.delete_attachment_request.DeleteAttachmentRequest = {
            "attachment_id": attachment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_connection(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        connection_id: "capo_networkmanager.types.connection_id.ConnectionId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> (
        "capo_networkmanager.types.delete_connection_response.DeleteConnectionResponse"
    ):
        """<p>Deletes the specified connection in your global network.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            connection_id (str): <p>The ID of the connection.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_connection_request.DeleteConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_connection_response.DeleteConnectionResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_connection

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_connection.async_delete_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteConnection")
        )
        input_: capo_networkmanager.types.delete_connection_request.DeleteConnectionRequest = {
            "global_network_id": global_network_id,
            "connection_id": connection_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_connect_peer(
        self,
        *,
        connect_peer_id: "capo_networkmanager.types.connect_peer_id.ConnectPeerId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.delete_connect_peer_response.DeleteConnectPeerResponse":
        """<p>Deletes a Connect peer.</p>

        Args:
            connect_peer_id (str): <p>The ID of the deleted Connect peer.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_connect_peer_request.DeleteConnectPeerRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_connect_peer_response.DeleteConnectPeerResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_connect_peer

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_connect_peer.async_delete_connect_peer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteConnectPeer")
        )
        input_: capo_networkmanager.types.delete_connect_peer_request.DeleteConnectPeerRequest = {
            "connect_peer_id": connect_peer_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_context_store(
        self,
        *,
        context_store_id: "capo_networkmanager.types.context_store_id.ContextStoreId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.delete_context_store_response.DeleteContextStoreResponse":
        """<p>Deletes a context store. The context store must be in the <code>AVAILABLE</code> state. You must disassociate all transit gateways from the context store before you can delete it.</p>

        Args:
            context_store_id (str): <p>The ID of the context store to delete.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_context_store_request.DeleteContextStoreRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_context_store_response.DeleteContextStoreResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_context_store

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_context_store.async_delete_context_store(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteContextStore")
        )
        input_: capo_networkmanager.types.delete_context_store_request.DeleteContextStoreRequest = {
            "context_store_id": context_store_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_core_network(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.delete_core_network_response.DeleteCoreNetworkResponse":
        """<p>Deletes a core network along with all core network policies. This can only be done if there are no attachments on a core network.</p>

        Args:
            core_network_id (str): <p>The network ID of the deleted core network.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_core_network_request.DeleteCoreNetworkRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_core_network_response.DeleteCoreNetworkResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_core_network

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_core_network.async_delete_core_network(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteCoreNetwork")
        )
        input_: capo_networkmanager.types.delete_core_network_request.DeleteCoreNetworkRequest = {
            "core_network_id": core_network_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_core_network_policy_version(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        policy_version_id: "capo_networkmanager.types.integer.Integer",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.delete_core_network_policy_version_response.DeleteCoreNetworkPolicyVersionResponse":
        """<p>Deletes a policy version from a core network. You can't delete the current LIVE policy.</p>

        Args:
            core_network_id (str): <p>The ID of a core network for the deleted policy.</p>
            policy_version_id (int): <p>The version ID of the deleted policy.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_core_network_policy_version_request.DeleteCoreNetworkPolicyVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_core_network_policy_version_response.DeleteCoreNetworkPolicyVersionResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_core_network_policy_version

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_core_network_policy_version.async_delete_core_network_policy_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteCoreNetworkPolicyVersion")
        )
        input_: capo_networkmanager.types.delete_core_network_policy_version_request.DeleteCoreNetworkPolicyVersionRequest = {
            "core_network_id": core_network_id,
            "policy_version_id": policy_version_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_core_network_prefix_list_association(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        prefix_list_arn: "capo_networkmanager.types.prefix_list_arn.PrefixListArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.delete_core_network_prefix_list_association_response.DeleteCoreNetworkPrefixListAssociationResponse":
        """<p>Deletes an association between a core network and a prefix list.</p>

        Args:
            core_network_id (str): <p>The ID of the core network from which to delete the prefix list association.</p>
            prefix_list_arn (str): <p>The ARN of the prefix list to disassociate from the core network.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_core_network_prefix_list_association_request.DeleteCoreNetworkPrefixListAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_core_network_prefix_list_association_response.DeleteCoreNetworkPrefixListAssociationResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_core_network_prefix_list_association

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_core_network_prefix_list_association.async_delete_core_network_prefix_list_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteCoreNetworkPrefixListAssociation")
        )
        input_: capo_networkmanager.types.delete_core_network_prefix_list_association_request.DeleteCoreNetworkPrefixListAssociationRequest = {
            "core_network_id": core_network_id,
            "prefix_list_arn": prefix_list_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_device(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        device_id: "capo_networkmanager.types.device_id.DeviceId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.delete_device_response.DeleteDeviceResponse":
        """<p>Deletes an existing device. You must first disassociate the device from any links and customer gateways.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            device_id (str): <p>The ID of the device.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_device_request.DeleteDeviceRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_device_response.DeleteDeviceResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_device

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_device.async_delete_device(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_networkmanager.types.delete_device_response.DeleteDeviceResponse",
        ) -> dict[str, Any]:
            import capo_networkmanager.types.delete_device_response

            return capo_networkmanager.types.delete_device_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DeleteDevice", redact_output=_redact_output),
        )
        input_: capo_networkmanager.types.delete_device_request.DeleteDeviceRequest = {
            "global_network_id": global_network_id,
            "device_id": device_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_global_network(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.delete_global_network_response.DeleteGlobalNetworkResponse":
        """<p>Deletes an existing global network. You must first delete all global network objects (devices, links, and sites), deregister all transit gateways, and delete any core networks.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_global_network_request.DeleteGlobalNetworkRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_global_network_response.DeleteGlobalNetworkResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_global_network

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_global_network.async_delete_global_network(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteGlobalNetwork")
        )
        input_: capo_networkmanager.types.delete_global_network_request.DeleteGlobalNetworkRequest = {
            "global_network_id": global_network_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_link(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        link_id: "capo_networkmanager.types.link_id.LinkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.delete_link_response.DeleteLinkResponse":
        """<p>Deletes an existing link. You must first disassociate the link from any devices and customer gateways.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            link_id (str): <p>The ID of the link.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_link_request.DeleteLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_link_response.DeleteLinkResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_link

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_link.async_delete_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteLink")
        )
        input_: capo_networkmanager.types.delete_link_request.DeleteLinkRequest = {
            "global_network_id": global_network_id,
            "link_id": link_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_network_scope(
        self,
        *,
        network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.delete_network_scope_response.DeleteNetworkScopeResponse":
        """<p>Deletes a network scope. You can delete a network scope that is in the <code>AVAILABLE</code>, <code>UPDATING</code>, or <code>FAILED</code> state. The response returns the network scope in the <code>DELETING</code> state. <code>GetNetworkScope</code> and <code>ListNetworkScopes</code> return the network scope while it's being deleted and for 2 hours after it's deleted. This operation is idempotent: if the network scope is already <code>DELETING</code>, or it became <code>DELETED</code> less than 2 hours ago, the operation returns it unchanged. After that, the operation returns <code>ResourceNotFoundException</code>.</p>

        Args:
            network_scope_id (str): <p>The ID of the network scope to delete.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Deleting a network scope

            >>> await client.delete_network_scope(network_scope_id='network-scope-0123456789abcdef0')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_network_scope_request.DeleteNetworkScopeRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_network_scope_response.DeleteNetworkScopeResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_network_scope

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_network_scope.async_delete_network_scope(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteNetworkScope")
        )
        input_: capo_networkmanager.types.delete_network_scope_request.DeleteNetworkScopeRequest = {
            "network_scope_id": network_scope_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_peering(
        self,
        *,
        peering_id: "capo_networkmanager.types.peering_id.PeeringId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.delete_peering_response.DeletePeeringResponse":
        """<p>Deletes an existing peering connection.</p>

        Args:
            peering_id (str): <p>The ID of the peering connection to delete.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_peering_request.DeletePeeringRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_peering_response.DeletePeeringResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_peering

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_peering.async_delete_peering(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeletePeering")
        )
        input_: capo_networkmanager.types.delete_peering_request.DeletePeeringRequest = {
            "peering_id": peering_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_resource_policy(
        self,
        *,
        resource_arn: "capo_networkmanager.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.delete_resource_policy_response.DeleteResourcePolicyResponse":
        """<p>Deletes a resource policy for the specified resource. This revokes the access of the principals specified in the resource policy.</p>

        Args:
            resource_arn (str): <p>The ARN of the policy to delete.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_resource_policy_request.DeleteResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_resource_policy_response.DeleteResourcePolicyResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_resource_policy

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_resource_policy.async_delete_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteResourcePolicy")
        )
        input_: capo_networkmanager.types.delete_resource_policy_request.DeleteResourcePolicyRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_site(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        site_id: "capo_networkmanager.types.site_id.SiteId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.delete_site_response.DeleteSiteResponse":
        """<p>Deletes an existing site. The site cannot be associated with any device or link.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            site_id (str): <p>The ID of the site.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_site_request.DeleteSiteRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_site_response.DeleteSiteResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_site

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_site.async_delete_site(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_networkmanager.types.delete_site_response.DeleteSiteResponse",
        ) -> dict[str, Any]:
            import capo_networkmanager.types.delete_site_response

            return capo_networkmanager.types.delete_site_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DeleteSite", redact_output=_redact_output),
        )
        input_: capo_networkmanager.types.delete_site_request.DeleteSiteRequest = {
            "global_network_id": global_network_id,
            "site_id": site_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_sse_connect(
        self,
        *,
        sse_connect_id: "capo_networkmanager.types.sse_connect_id.SseConnectId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        dry_run: Optional["capo_networkmanager.types.boolean.Boolean"] = None,
    ) -> (
        "capo_networkmanager.types.delete_sse_connect_response.DeleteSseConnectResponse"
    ):
        """<p>Deletes an SSE connect. You must delete all attachments of the SSE connect before you delete it. Deleting an SSE connect doesn't cancel your subscription with the SSE provider.</p>

        Args:
            sse_connect_id (str): <p>The ID of the SSE connect to delete.</p>
            dry_run (bool, optional): <p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>AccessDeniedException</code>.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.dry_run_operation.DryRunOperation: <p>You have the required permissions. You specified the <code>DryRun</code> parameter, so the request didn't run.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To delete an SSE connect
            The following example deletes an SSE connect that has no attachments.

            >>> await client.delete_sse_connect(sse_connect_id='sse-connect-1234567890abcdef0')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_sse_connect_request.DeleteSseConnectRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_sse_connect_response.DeleteSseConnectResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_sse_connect

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_sse_connect.async_delete_sse_connect(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteSseConnect")
        )
        input_: capo_networkmanager.types.delete_sse_connect_request.DeleteSseConnectRequest = {
            "sse_connect_id": sse_connect_id
        }
        if dry_run is not None:
            input_["dry_run"] = dry_run

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_sse_connect_transit_gateway_attachment(
        self,
        *,
        sse_connect_transit_gateway_attachment_id: "capo_networkmanager.types.sse_connect_transit_gateway_attachment_id.SseConnectTransitGatewayAttachmentId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        dry_run: Optional["capo_networkmanager.types.boolean.Boolean"] = None,
    ) -> "capo_networkmanager.types.delete_sse_connect_transit_gateway_attachment_response.DeleteSseConnectTransitGatewayAttachmentResponse":
        """<p>Deletes an SSE connect transit gateway attachment. Before you delete the attachment, update the transit gateway route tables that direct traffic to it.</p>

        Args:
            sse_connect_transit_gateway_attachment_id (str): <p>The ID of the SSE connect transit gateway attachment to delete.</p>
            dry_run (bool, optional): <p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>AccessDeniedException</code>.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.dry_run_operation.DryRunOperation: <p>You have the required permissions. You specified the <code>DryRun</code> parameter, so the request didn't run.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To delete an SSE connect transit gateway attachment
            The following example deletes an SSE connect transit gateway attachment.

            >>> await client.delete_sse_connect_transit_gateway_attachment(sse_connect_transit_gateway_attachment_id='sse-connect-tgw-attach-1234567890abcdef0')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.delete_sse_connect_transit_gateway_attachment_request.DeleteSseConnectTransitGatewayAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.delete_sse_connect_transit_gateway_attachment_response.DeleteSseConnectTransitGatewayAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.delete_sse_connect_transit_gateway_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.delete_sse_connect_transit_gateway_attachment.async_delete_sse_connect_transit_gateway_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DeleteSseConnectTransitGatewayAttachment"),
        )
        input_: capo_networkmanager.types.delete_sse_connect_transit_gateway_attachment_request.DeleteSseConnectTransitGatewayAttachmentRequest = {
            "sse_connect_transit_gateway_attachment_id": sse_connect_transit_gateway_attachment_id
        }
        if dry_run is not None:
            input_["dry_run"] = dry_run

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def deregister_transit_gateway(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        transit_gateway_arn: "capo_networkmanager.types.transit_gateway_arn.TransitGatewayArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.deregister_transit_gateway_response.DeregisterTransitGatewayResponse":
        """<p>Deregisters a transit gateway from your global network. This action does not delete your transit gateway, or modify any of its attachments. This action removes any customer gateway associations.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            transit_gateway_arn (str): <p>The Amazon Resource Name (ARN) of the transit gateway.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.deregister_transit_gateway_request.DeregisterTransitGatewayRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.deregister_transit_gateway_response.DeregisterTransitGatewayResponse"
        ]:
            import capo_networkmanager._operations.network_manager.deregister_transit_gateway

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.deregister_transit_gateway.async_deregister_transit_gateway(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeregisterTransitGateway")
        )
        input_: capo_networkmanager.types.deregister_transit_gateway_request.DeregisterTransitGatewayRequest = {
            "global_network_id": global_network_id,
            "transit_gateway_arn": transit_gateway_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_global_networks(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        global_network_ids: Optional[
            "capo_networkmanager.types.global_network_id_list.GlobalNetworkIdList"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.describe_global_networks_response.DescribeGlobalNetworksResponse":
        """<p>Describes one or more global networks. By default, all global networks are described. To describe the objects in your global network, you must use the appropriate <code>Get*</code> action. For example, to list the transit gateways in your global network, use <a>GetTransitGatewayRegistrations</a>.</p>

        Args:
            global_network_ids (list[str], optional): <p>The IDs of one or more global networks. The maximum is 10.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.describe_global_networks_request.DescribeGlobalNetworksRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.describe_global_networks_response.DescribeGlobalNetworksResponse"
        ]:
            import capo_networkmanager._operations.network_manager.describe_global_networks

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.describe_global_networks.async_describe_global_networks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeGlobalNetworks")
        )
        input_: capo_networkmanager.types.describe_global_networks_request.DescribeGlobalNetworksRequest = {}
        if global_network_ids is not None:
            input_["global_network_ids"] = global_network_ids
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_describe_global_networks(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        global_network_ids: Optional[
            "capo_networkmanager.types.global_network_id_list.GlobalNetworkIdList"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.global_network.GlobalNetwork]":
        _token = next_token
        while True:
            _response = await self.describe_global_networks(
                config_overrides=config_overrides,
                global_network_ids=global_network_ids,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("global_networks",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def disassociate_connect_peer(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        connect_peer_id: "capo_networkmanager.types.connect_peer_id.ConnectPeerId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.disassociate_connect_peer_response.DisassociateConnectPeerResponse":
        """<p>Disassociates a core network Connect peer from a device and a link. </p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            connect_peer_id (str): <p>The ID of the Connect peer to disassociate from a device.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.disassociate_connect_peer_request.DisassociateConnectPeerRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.disassociate_connect_peer_response.DisassociateConnectPeerResponse"
        ]:
            import capo_networkmanager._operations.network_manager.disassociate_connect_peer

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.disassociate_connect_peer.async_disassociate_connect_peer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateConnectPeer")
        )
        input_: capo_networkmanager.types.disassociate_connect_peer_request.DisassociateConnectPeerRequest = {
            "global_network_id": global_network_id,
            "connect_peer_id": connect_peer_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_context_store(
        self,
        *,
        context_store_id: "capo_networkmanager.types.context_store_id.ContextStoreId",
        transit_gateway_arn: "capo_networkmanager.types.transit_gateway_arn.TransitGatewayArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.disassociate_context_store_response.DisassociateContextStoreResponse":
        """<p>Disassociates a transit gateway from a context store. The association must be in the <code>ASSOCIATED</code> or <code>FAILED</code> state. The association stays in the <code>DISASSOCIATING</code> state until the disassociation completes.</p>

        Args:
            context_store_id (str): <p>The ID of the context store.</p>
            transit_gateway_arn (str): <p>The Amazon Resource Name (ARN) of the transit gateway to disassociate from the context store.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.disassociate_context_store_request.DisassociateContextStoreRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.disassociate_context_store_response.DisassociateContextStoreResponse"
        ]:
            import capo_networkmanager._operations.network_manager.disassociate_context_store

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.disassociate_context_store.async_disassociate_context_store(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateContextStore")
        )
        input_: capo_networkmanager.types.disassociate_context_store_request.DisassociateContextStoreRequest = {
            "context_store_id": context_store_id,
            "transit_gateway_arn": transit_gateway_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_customer_gateway(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        customer_gateway_arn: "capo_networkmanager.types.customer_gateway_arn.CustomerGatewayArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.disassociate_customer_gateway_response.DisassociateCustomerGatewayResponse":
        """<p>Disassociates a customer gateway from a device and a link.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            customer_gateway_arn (str): <p>The Amazon Resource Name (ARN) of the customer gateway.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.disassociate_customer_gateway_request.DisassociateCustomerGatewayRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.disassociate_customer_gateway_response.DisassociateCustomerGatewayResponse"
        ]:
            import capo_networkmanager._operations.network_manager.disassociate_customer_gateway

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.disassociate_customer_gateway.async_disassociate_customer_gateway(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateCustomerGateway")
        )
        input_: capo_networkmanager.types.disassociate_customer_gateway_request.DisassociateCustomerGatewayRequest = {
            "global_network_id": global_network_id,
            "customer_gateway_arn": customer_gateway_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_link(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        device_id: "capo_networkmanager.types.device_id.DeviceId",
        link_id: "capo_networkmanager.types.link_id.LinkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> (
        "capo_networkmanager.types.disassociate_link_response.DisassociateLinkResponse"
    ):
        """<p>Disassociates an existing device from a link. You must first disassociate any customer gateways that are associated with the link.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            device_id (str): <p>The ID of the device.</p>
            link_id (str): <p>The ID of the link.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.disassociate_link_request.DisassociateLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.disassociate_link_response.DisassociateLinkResponse"
        ]:
            import capo_networkmanager._operations.network_manager.disassociate_link

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.disassociate_link.async_disassociate_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateLink")
        )
        input_: capo_networkmanager.types.disassociate_link_request.DisassociateLinkRequest = {
            "global_network_id": global_network_id,
            "device_id": device_id,
            "link_id": link_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_network_scope_principal(
        self,
        *,
        network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId",
        principal: "capo_networkmanager.types.principal.Principal",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.disassociate_network_scope_principal_response.DisassociateNetworkScopePrincipalResponse":
        """<p>Disassociates a principal from a network scope. The network scope must be in the <code>AVAILABLE</code> state. This operation is idempotent: if the principal is already <code>DISASSOCIATING</code>, the operation returns it unchanged. When the removal is complete, the principal is deleted, and later requests return <code>ResourceNotFoundException</code>. The principal is returned in a transitional state. To track it, call <code>ListNetworkScopePrincipals</code>. An association becomes <code>ASSOCIATED</code> or <code>FAILED</code>. A disassociated principal is removed and is no longer returned.</p>

        Args:
            network_scope_id (str): <p>The ID of the network scope to disassociate the principal from.</p>
            principal (str): <p>The principal to disassociate.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Disassociating an account from a network scope

            >>> await client.disassociate_network_scope_principal(network_scope_id='network-scope-0123456789abcdef0', principal='444455556666')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.disassociate_network_scope_principal_request.DisassociateNetworkScopePrincipalRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.disassociate_network_scope_principal_response.DisassociateNetworkScopePrincipalResponse"
        ]:
            import capo_networkmanager._operations.network_manager.disassociate_network_scope_principal

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.disassociate_network_scope_principal.async_disassociate_network_scope_principal(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateNetworkScopePrincipal")
        )
        input_: capo_networkmanager.types.disassociate_network_scope_principal_request.DisassociateNetworkScopePrincipalRequest = {
            "network_scope_id": network_scope_id,
            "principal": principal,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_transit_gateway_connect_peer(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        transit_gateway_connect_peer_arn: "capo_networkmanager.types.transit_gateway_connect_peer_arn.TransitGatewayConnectPeerArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.disassociate_transit_gateway_connect_peer_response.DisassociateTransitGatewayConnectPeerResponse":
        """<p>Disassociates a transit gateway Connect peer from a device and link.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            transit_gateway_connect_peer_arn (str): <p>The Amazon Resource Name (ARN) of the transit gateway Connect peer.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.disassociate_transit_gateway_connect_peer_request.DisassociateTransitGatewayConnectPeerRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.disassociate_transit_gateway_connect_peer_response.DisassociateTransitGatewayConnectPeerResponse"
        ]:
            import capo_networkmanager._operations.network_manager.disassociate_transit_gateway_connect_peer

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.disassociate_transit_gateway_connect_peer.async_disassociate_transit_gateway_connect_peer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateTransitGatewayConnectPeer")
        )
        input_: capo_networkmanager.types.disassociate_transit_gateway_connect_peer_request.DisassociateTransitGatewayConnectPeerRequest = {
            "global_network_id": global_network_id,
            "transit_gateway_connect_peer_arn": transit_gateway_connect_peer_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def execute_core_network_change_set(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        policy_version_id: "capo_networkmanager.types.integer.Integer",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.execute_core_network_change_set_response.ExecuteCoreNetworkChangeSetResponse":
        """<p>Executes a change set on your core network. Deploys changes globally based on the policy submitted..</p>

        Args:
            core_network_id (str): <p>The ID of a core network.</p>
            policy_version_id (int): <p>The ID of the policy version.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.execute_core_network_change_set_request.ExecuteCoreNetworkChangeSetRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.execute_core_network_change_set_response.ExecuteCoreNetworkChangeSetResponse"
        ]:
            import capo_networkmanager._operations.network_manager.execute_core_network_change_set

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.execute_core_network_change_set.async_execute_core_network_change_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ExecuteCoreNetworkChangeSet")
        )
        input_: capo_networkmanager.types.execute_core_network_change_set_request.ExecuteCoreNetworkChangeSetRequest = {
            "core_network_id": core_network_id,
            "policy_version_id": policy_version_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_connect_attachment(
        self,
        *,
        attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.get_connect_attachment_response.GetConnectAttachmentResponse":
        """<p>Returns information about a core network Connect attachment.</p>

        Args:
            attachment_id (str): <p>The ID of the attachment.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_connect_attachment_request.GetConnectAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_connect_attachment_response.GetConnectAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_connect_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_connect_attachment.async_get_connect_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetConnectAttachment")
        )
        input_: capo_networkmanager.types.get_connect_attachment_request.GetConnectAttachmentRequest = {
            "attachment_id": attachment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_connections(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        connection_ids: Optional[
            "capo_networkmanager.types.connection_id_list.ConnectionIdList"
        ] = None,
        device_id: Optional["capo_networkmanager.types.device_id.DeviceId"] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.get_connections_response.GetConnectionsResponse":
        """<p>Gets information about one or more of your connections in a global network.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            connection_ids (list[str], optional): <p>One or more connection IDs.</p>
            device_id (str, optional): <p>The ID of the device.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_connections_request.GetConnectionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_connections_response.GetConnectionsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_connections

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_connections.async_get_connections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetConnections")
        )
        input_: capo_networkmanager.types.get_connections_request.GetConnectionsRequest = {
            "global_network_id": global_network_id
        }
        if connection_ids is not None:
            input_["connection_ids"] = connection_ids
        if device_id is not None:
            input_["device_id"] = device_id
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_connections(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        connection_ids: Optional[
            "capo_networkmanager.types.connection_id_list.ConnectionIdList"
        ] = None,
        device_id: Optional["capo_networkmanager.types.device_id.DeviceId"] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.connection.Connection]":
        _token = next_token
        while True:
            _response = await self.get_connections(
                config_overrides=config_overrides,
                global_network_id=global_network_id,
                connection_ids=connection_ids,
                device_id=device_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("connections",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_connect_peer(
        self,
        *,
        connect_peer_id: "capo_networkmanager.types.connect_peer_id.ConnectPeerId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.get_connect_peer_response.GetConnectPeerResponse":
        """<p>Returns information about a core network Connect peer.</p>

        Args:
            connect_peer_id (str): <p>The ID of the Connect peer.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_connect_peer_request.GetConnectPeerRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_connect_peer_response.GetConnectPeerResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_connect_peer

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_connect_peer.async_get_connect_peer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetConnectPeer")
        )
        input_: capo_networkmanager.types.get_connect_peer_request.GetConnectPeerRequest = {
            "connect_peer_id": connect_peer_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_connect_peer_associations(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        connect_peer_ids: Optional[
            "capo_networkmanager.types.connect_peer_id_list.ConnectPeerIdList"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.get_connect_peer_associations_response.GetConnectPeerAssociationsResponse":
        """<p>Returns information about a core network Connect peer associations.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            connect_peer_ids (list[str], optional): <p>The IDs of the Connect peers.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_connect_peer_associations_request.GetConnectPeerAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_connect_peer_associations_response.GetConnectPeerAssociationsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_connect_peer_associations

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_connect_peer_associations.async_get_connect_peer_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetConnectPeerAssociations")
        )
        input_: capo_networkmanager.types.get_connect_peer_associations_request.GetConnectPeerAssociationsRequest = {
            "global_network_id": global_network_id
        }
        if connect_peer_ids is not None:
            input_["connect_peer_ids"] = connect_peer_ids
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_connect_peer_associations(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        connect_peer_ids: Optional[
            "capo_networkmanager.types.connect_peer_id_list.ConnectPeerIdList"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.connect_peer_association.ConnectPeerAssociation]":
        _token = next_token
        while True:
            _response = await self.get_connect_peer_associations(
                config_overrides=config_overrides,
                global_network_id=global_network_id,
                connect_peer_ids=connect_peer_ids,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("connect_peer_associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_context_store(
        self,
        *,
        context_store_id: "capo_networkmanager.types.context_store_id.ContextStoreId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.get_context_store_response.GetContextStoreResponse":
        """<p>Returns information about a context store.</p>

        Args:
            context_store_id (str): <p>The ID of the context store.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_context_store_request.GetContextStoreRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_context_store_response.GetContextStoreResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_context_store

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_context_store.async_get_context_store(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetContextStore")
        )
        input_: capo_networkmanager.types.get_context_store_request.GetContextStoreRequest = {
            "context_store_id": context_store_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_context_store_association(
        self,
        *,
        context_store_id: "capo_networkmanager.types.context_store_id.ContextStoreId",
        transit_gateway_arn: "capo_networkmanager.types.transit_gateway_arn.TransitGatewayArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.get_context_store_association_response.GetContextStoreAssociationResponse":
        """<p>Returns information about the association between a context store and a transit gateway.</p>

        Args:
            context_store_id (str): <p>The ID of the context store.</p>
            transit_gateway_arn (str): <p>The Amazon Resource Name (ARN) of the transit gateway.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_context_store_association_request.GetContextStoreAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_context_store_association_response.GetContextStoreAssociationResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_context_store_association

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_context_store_association.async_get_context_store_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetContextStoreAssociation")
        )
        input_: capo_networkmanager.types.get_context_store_association_request.GetContextStoreAssociationRequest = {
            "context_store_id": context_store_id,
            "transit_gateway_arn": transit_gateway_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_context_version(
        self,
        *,
        context_store_id: "capo_networkmanager.types.context_store_id.ContextStoreId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.get_context_version_response.GetContextVersionResponse":
        """<p>Returns the current version of the context entries of a context store. The context store must be in the <code>AVAILABLE</code> state.</p>

        Args:
            context_store_id (str): <p>The ID of the context store.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_context_version_request.GetContextVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_context_version_response.GetContextVersionResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_context_version

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_context_version.async_get_context_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetContextVersion")
        )
        input_: capo_networkmanager.types.get_context_version_request.GetContextVersionRequest = {
            "context_store_id": context_store_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_core_network(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.get_core_network_response.GetCoreNetworkResponse":
        """<p>Returns information about the LIVE policy for a core network.</p>

        Args:
            core_network_id (str): <p>The ID of a core network.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_core_network_request.GetCoreNetworkRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_core_network_response.GetCoreNetworkResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_core_network

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_core_network.async_get_core_network(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCoreNetwork")
        )
        input_: capo_networkmanager.types.get_core_network_request.GetCoreNetworkRequest = {
            "core_network_id": core_network_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_core_network_change_events(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        policy_version_id: "capo_networkmanager.types.integer.Integer",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.get_core_network_change_events_response.GetCoreNetworkChangeEventsResponse":
        """<p>Returns information about a core network change event.</p>

        Args:
            core_network_id (str): <p>The ID of a core network.</p>
            policy_version_id (int): <p>The ID of the policy version.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_core_network_change_events_request.GetCoreNetworkChangeEventsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_core_network_change_events_response.GetCoreNetworkChangeEventsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_core_network_change_events

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_core_network_change_events.async_get_core_network_change_events(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCoreNetworkChangeEvents")
        )
        input_: capo_networkmanager.types.get_core_network_change_events_request.GetCoreNetworkChangeEventsRequest = {
            "core_network_id": core_network_id,
            "policy_version_id": policy_version_id,
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_core_network_change_events(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        policy_version_id: "capo_networkmanager.types.integer.Integer",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.core_network_change_event.CoreNetworkChangeEvent]":
        _token = next_token
        while True:
            _response = await self.get_core_network_change_events(
                config_overrides=config_overrides,
                core_network_id=core_network_id,
                policy_version_id=policy_version_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("core_network_change_events",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_core_network_change_set(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        policy_version_id: "capo_networkmanager.types.integer.Integer",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.get_core_network_change_set_response.GetCoreNetworkChangeSetResponse":
        """<p>Returns a change set between the LIVE core network policy and a submitted policy.</p>

        Args:
            core_network_id (str): <p>The ID of a core network.</p>
            policy_version_id (int): <p>The ID of the policy version.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_core_network_change_set_request.GetCoreNetworkChangeSetRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_core_network_change_set_response.GetCoreNetworkChangeSetResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_core_network_change_set

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_core_network_change_set.async_get_core_network_change_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCoreNetworkChangeSet")
        )
        input_: capo_networkmanager.types.get_core_network_change_set_request.GetCoreNetworkChangeSetRequest = {
            "core_network_id": core_network_id,
            "policy_version_id": policy_version_id,
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_core_network_change_set(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        policy_version_id: "capo_networkmanager.types.integer.Integer",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> (
        "AsyncIterator[capo_networkmanager.types.core_network_change.CoreNetworkChange]"
    ):
        _token = next_token
        while True:
            _response = await self.get_core_network_change_set(
                config_overrides=config_overrides,
                core_network_id=core_network_id,
                policy_version_id=policy_version_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("core_network_changes",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_core_network_policy(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        policy_version_id: Optional["capo_networkmanager.types.integer.Integer"] = None,
        alias: Optional[
            "capo_networkmanager.types.core_network_policy_alias.CoreNetworkPolicyAlias"
        ] = None,
    ) -> "capo_networkmanager.types.get_core_network_policy_response.GetCoreNetworkPolicyResponse":
        """<p>Returns details about a core network policy. You can get details about your current live policy or any previous policy version.</p>

        Args:
            core_network_id (str): <p>The ID of a core network.</p>
            policy_version_id (int, optional): <p>The ID of a core network policy version.</p>
            alias (capo_networkmanager.types.core_network_policy_alias.CoreNetworkPolicyAlias, optional): <p>The alias of a core network policy </p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_core_network_policy_request.GetCoreNetworkPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_core_network_policy_response.GetCoreNetworkPolicyResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_core_network_policy

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_core_network_policy.async_get_core_network_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCoreNetworkPolicy")
        )
        input_: capo_networkmanager.types.get_core_network_policy_request.GetCoreNetworkPolicyRequest = {
            "core_network_id": core_network_id
        }
        if policy_version_id is not None:
            input_["policy_version_id"] = policy_version_id
        if alias is not None:
            input_["alias"] = alias

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_customer_gateway_associations(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        customer_gateway_arns: Optional[
            "capo_networkmanager.types.customer_gateway_arn_list.CustomerGatewayArnList"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.get_customer_gateway_associations_response.GetCustomerGatewayAssociationsResponse":
        """<p>Gets the association information for customer gateways that are associated with devices and links in your global network.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            customer_gateway_arns (list[str], optional): <p>One or more customer gateway Amazon Resource Names (ARNs). The maximum is 10.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_customer_gateway_associations_request.GetCustomerGatewayAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_customer_gateway_associations_response.GetCustomerGatewayAssociationsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_customer_gateway_associations

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_customer_gateway_associations.async_get_customer_gateway_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCustomerGatewayAssociations")
        )
        input_: capo_networkmanager.types.get_customer_gateway_associations_request.GetCustomerGatewayAssociationsRequest = {
            "global_network_id": global_network_id
        }
        if customer_gateway_arns is not None:
            input_["customer_gateway_arns"] = customer_gateway_arns
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_customer_gateway_associations(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        customer_gateway_arns: Optional[
            "capo_networkmanager.types.customer_gateway_arn_list.CustomerGatewayArnList"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.customer_gateway_association.CustomerGatewayAssociation]":
        _token = next_token
        while True:
            _response = await self.get_customer_gateway_associations(
                config_overrides=config_overrides,
                global_network_id=global_network_id,
                customer_gateway_arns=customer_gateway_arns,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("customer_gateway_associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_devices(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        device_ids: Optional[
            "capo_networkmanager.types.device_id_list.DeviceIdList"
        ] = None,
        site_id: Optional["capo_networkmanager.types.site_id.SiteId"] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.get_devices_response.GetDevicesResponse":
        """<p>Gets information about one or more of your devices in a global network.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            device_ids (list[str], optional): <p>One or more device IDs. The maximum is 10.</p>
            site_id (str, optional): <p>The ID of the site.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_devices_request.GetDevicesRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_devices_response.GetDevicesResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_devices

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_devices.async_get_devices(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_networkmanager.types.get_devices_response.GetDevicesResponse",
        ) -> dict[str, Any]:
            import capo_networkmanager.types.get_devices_response

            return capo_networkmanager.types.get_devices_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetDevices", redact_output=_redact_output),
        )
        input_: capo_networkmanager.types.get_devices_request.GetDevicesRequest = {
            "global_network_id": global_network_id
        }
        if device_ids is not None:
            input_["device_ids"] = device_ids
        if site_id is not None:
            input_["site_id"] = site_id
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_devices(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        device_ids: Optional[
            "capo_networkmanager.types.device_id_list.DeviceIdList"
        ] = None,
        site_id: Optional["capo_networkmanager.types.site_id.SiteId"] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.device.Device]":
        _token = next_token
        while True:
            _response = await self.get_devices(
                config_overrides=config_overrides,
                global_network_id=global_network_id,
                device_ids=device_ids,
                site_id=site_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("devices",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_direct_connect_gateway_attachment(
        self,
        *,
        attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.get_direct_connect_gateway_attachment_response.GetDirectConnectGatewayAttachmentResponse":
        """<p>Returns information about a specific Amazon Web Services Direct Connect gateway attachment.</p>

        Args:
            attachment_id (str): <p>The ID of the Direct Connect gateway attachment that you want to see details about.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_direct_connect_gateway_attachment_request.GetDirectConnectGatewayAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_direct_connect_gateway_attachment_response.GetDirectConnectGatewayAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_direct_connect_gateway_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_direct_connect_gateway_attachment.async_get_direct_connect_gateway_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDirectConnectGatewayAttachment")
        )
        input_: capo_networkmanager.types.get_direct_connect_gateway_attachment_request.GetDirectConnectGatewayAttachmentRequest = {
            "attachment_id": attachment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_link_associations(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        device_id: Optional["capo_networkmanager.types.device_id.DeviceId"] = None,
        link_id: Optional["capo_networkmanager.types.link_id.LinkId"] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.get_link_associations_response.GetLinkAssociationsResponse":
        """<p>Gets the link associations for a device or a link. Either the device ID or the link ID must be specified.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            device_id (str, optional): <p>The ID of the device.</p>
            link_id (str, optional): <p>The ID of the link.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_link_associations_request.GetLinkAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_link_associations_response.GetLinkAssociationsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_link_associations

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_link_associations.async_get_link_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetLinkAssociations")
        )
        input_: capo_networkmanager.types.get_link_associations_request.GetLinkAssociationsRequest = {
            "global_network_id": global_network_id
        }
        if device_id is not None:
            input_["device_id"] = device_id
        if link_id is not None:
            input_["link_id"] = link_id
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_link_associations(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        device_id: Optional["capo_networkmanager.types.device_id.DeviceId"] = None,
        link_id: Optional["capo_networkmanager.types.link_id.LinkId"] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.link_association.LinkAssociation]":
        _token = next_token
        while True:
            _response = await self.get_link_associations(
                config_overrides=config_overrides,
                global_network_id=global_network_id,
                device_id=device_id,
                link_id=link_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("link_associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_links(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        link_ids: Optional["capo_networkmanager.types.link_id_list.LinkIdList"] = None,
        site_id: Optional["capo_networkmanager.types.site_id.SiteId"] = None,
        type: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        provider: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.get_links_response.GetLinksResponse":
        """<p>Gets information about one or more links in a specified global network.</p> <p>If you specify the site ID, you cannot specify the type or provider in the same request. You can specify the type and provider in the same request.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            link_ids (list[str], optional): <p>One or more link IDs. The maximum is 10.</p>
            site_id (str, optional): <p>The ID of the site.</p>
            type (str, optional): <p>The link type.</p>
            provider (str, optional): <p>The link provider.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_links_request.GetLinksRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_links_response.GetLinksResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_links

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_links.async_get_links(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetLinks")
        )
        input_: capo_networkmanager.types.get_links_request.GetLinksRequest = {
            "global_network_id": global_network_id
        }
        if link_ids is not None:
            input_["link_ids"] = link_ids
        if site_id is not None:
            input_["site_id"] = site_id
        if type is not None:
            input_["type"] = type
        if provider is not None:
            input_["provider"] = provider
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_links(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        link_ids: Optional["capo_networkmanager.types.link_id_list.LinkIdList"] = None,
        site_id: Optional["capo_networkmanager.types.site_id.SiteId"] = None,
        type: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        provider: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.link.Link]":
        _token = next_token
        while True:
            _response = await self.get_links(
                config_overrides=config_overrides,
                global_network_id=global_network_id,
                link_ids=link_ids,
                site_id=site_id,
                type=type,
                provider=provider,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("links",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_network_resource_counts(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        resource_type: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.get_network_resource_counts_response.GetNetworkResourceCountsResponse":
        """<p>Gets the count of network resources, by resource type, for the specified global network.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            resource_type (str, optional): <p>The resource type.</p> <p>The following are the supported resource types for Direct Connect:</p> <ul> <li> <p> <code>dxcon</code> </p> </li> <li> <p> <code>dx-gateway</code> </p> </li> <li> <p> <code>dx-vif</code> </p> </li> </ul> <p>The following are the supported resource types for Network Manager:</p> <ul> <li> <p> <code>attachment</code> </p> </li> <li> <p> <code>connect-peer</code> </p> </li> <li> <p> <code>connection</code> </p> </li> <li> <p> <code>core-network</code> </p> </li> <li> <p> <code>device</code> </p> </li> <li> <p> <code>link</code> </p> </li> <li> <p> <code>peering</code> </p> </li> <li> <p> <code>site</code> </p> </li> </ul> <p>The following are the supported resource types for Amazon VPC:</p> <ul> <li> <p> <code>customer-gateway</code> </p> </li> <li> <p> <code>transit-gateway</code> </p> </li> <li> <p> <code>transit-gateway-attachment</code> </p> </li> <li> <p> <code>transit-gateway-connect-peer</code> </p> </li> <li> <p> <code>transit-gateway-route-table</code> </p> </li> <li> <p> <code>vpn-connection</code> </p> </li> </ul>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_network_resource_counts_request.GetNetworkResourceCountsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_network_resource_counts_response.GetNetworkResourceCountsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_network_resource_counts

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_network_resource_counts.async_get_network_resource_counts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetNetworkResourceCounts")
        )
        input_: capo_networkmanager.types.get_network_resource_counts_request.GetNetworkResourceCountsRequest = {
            "global_network_id": global_network_id
        }
        if resource_type is not None:
            input_["resource_type"] = resource_type
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_network_resource_counts(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        resource_type: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.network_resource_count.NetworkResourceCount]":
        _token = next_token
        while True:
            _response = await self.get_network_resource_counts(
                config_overrides=config_overrides,
                global_network_id=global_network_id,
                resource_type=resource_type,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("network_resource_counts",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_network_resource_relationships(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        core_network_id: Optional[
            "capo_networkmanager.types.core_network_id.CoreNetworkId"
        ] = None,
        registered_gateway_arn: Optional[
            "capo_networkmanager.types.resource_arn.ResourceArn"
        ] = None,
        aws_region: Optional[
            "capo_networkmanager.types.external_region_code.ExternalRegionCode"
        ] = None,
        account_id: Optional[
            "capo_networkmanager.types.aws_account_id.AWSAccountId"
        ] = None,
        resource_type: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        resource_arn: Optional[
            "capo_networkmanager.types.resource_arn.ResourceArn"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.get_network_resource_relationships_response.GetNetworkResourceRelationshipsResponse":
        """<p>Gets the network resource relationships for the specified global network.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            core_network_id (str, optional): <p>The ID of a core network.</p>
            registered_gateway_arn (str, optional): <p>The ARN of the registered gateway.</p>
            aws_region (str, optional): <p>The Amazon Web Services Region.</p>
            account_id (str, optional): <p>The Amazon Web Services account ID.</p>
            resource_type (str, optional): <p>The resource type.</p> <p>The following are the supported resource types for Direct Connect:</p> <ul> <li> <p> <code>dxcon</code> </p> </li> <li> <p> <code>dx-gateway</code> </p> </li> <li> <p> <code>dx-vif</code> </p> </li> </ul> <p>The following are the supported resource types for Network Manager:</p> <ul> <li> <p> <code>attachment</code> </p> </li> <li> <p> <code>connect-peer</code> </p> </li> <li> <p> <code>connection</code> </p> </li> <li> <p> <code>core-network</code> </p> </li> <li> <p> <code>device</code> </p> </li> <li> <p> <code>link</code> </p> </li> <li> <p> <code>peering</code> </p> </li> <li> <p> <code>site</code> </p> </li> </ul> <p>The following are the supported resource types for Amazon VPC:</p> <ul> <li> <p> <code>customer-gateway</code> </p> </li> <li> <p> <code>transit-gateway</code> </p> </li> <li> <p> <code>transit-gateway-attachment</code> </p> </li> <li> <p> <code>transit-gateway-connect-peer</code> </p> </li> <li> <p> <code>transit-gateway-route-table</code> </p> </li> <li> <p> <code>vpn-connection</code> </p> </li> </ul>
            resource_arn (str, optional): <p>The ARN of the gateway.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_network_resource_relationships_request.GetNetworkResourceRelationshipsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_network_resource_relationships_response.GetNetworkResourceRelationshipsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_network_resource_relationships

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_network_resource_relationships.async_get_network_resource_relationships(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetNetworkResourceRelationships")
        )
        input_: capo_networkmanager.types.get_network_resource_relationships_request.GetNetworkResourceRelationshipsRequest = {
            "global_network_id": global_network_id
        }
        if core_network_id is not None:
            input_["core_network_id"] = core_network_id
        if registered_gateway_arn is not None:
            input_["registered_gateway_arn"] = registered_gateway_arn
        if aws_region is not None:
            input_["aws_region"] = aws_region
        if account_id is not None:
            input_["account_id"] = account_id
        if resource_type is not None:
            input_["resource_type"] = resource_type
        if resource_arn is not None:
            input_["resource_arn"] = resource_arn
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_network_resource_relationships(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        core_network_id: Optional[
            "capo_networkmanager.types.core_network_id.CoreNetworkId"
        ] = None,
        registered_gateway_arn: Optional[
            "capo_networkmanager.types.resource_arn.ResourceArn"
        ] = None,
        aws_region: Optional[
            "capo_networkmanager.types.external_region_code.ExternalRegionCode"
        ] = None,
        account_id: Optional[
            "capo_networkmanager.types.aws_account_id.AWSAccountId"
        ] = None,
        resource_type: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        resource_arn: Optional[
            "capo_networkmanager.types.resource_arn.ResourceArn"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.relationship.Relationship]":
        _token = next_token
        while True:
            _response = await self.get_network_resource_relationships(
                config_overrides=config_overrides,
                global_network_id=global_network_id,
                core_network_id=core_network_id,
                registered_gateway_arn=registered_gateway_arn,
                aws_region=aws_region,
                account_id=account_id,
                resource_type=resource_type,
                resource_arn=resource_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("relationships",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_network_resources(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        core_network_id: Optional[
            "capo_networkmanager.types.core_network_id.CoreNetworkId"
        ] = None,
        registered_gateway_arn: Optional[
            "capo_networkmanager.types.resource_arn.ResourceArn"
        ] = None,
        aws_region: Optional[
            "capo_networkmanager.types.external_region_code.ExternalRegionCode"
        ] = None,
        account_id: Optional[
            "capo_networkmanager.types.aws_account_id.AWSAccountId"
        ] = None,
        resource_type: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        resource_arn: Optional[
            "capo_networkmanager.types.resource_arn.ResourceArn"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.get_network_resources_response.GetNetworkResourcesResponse":
        """<p>Describes the network resources for the specified global network.</p> <p>The results include information from the corresponding Describe call for the resource, minus any sensitive information such as pre-shared keys.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            core_network_id (str, optional): <p>The ID of a core network.</p>
            registered_gateway_arn (str, optional): <p>The ARN of the gateway.</p>
            aws_region (str, optional): <p>The Amazon Web Services Region.</p>
            account_id (str, optional): <p>The Amazon Web Services account ID.</p>
            resource_type (str, optional): <p>The resource type.</p> <p>The following are the supported resource types for Direct Connect:</p> <ul> <li> <p> <code>dxcon</code> </p> </li> <li> <p> <code>dx-gateway</code> </p> </li> <li> <p> <code>dx-vif</code> </p> </li> </ul> <p>The following are the supported resource types for Network Manager:</p> <ul> <li> <p> <code>attachment</code> </p> </li> <li> <p> <code>connect-peer</code> </p> </li> <li> <p> <code>connection</code> </p> </li> <li> <p> <code>core-network</code> </p> </li> <li> <p> <code>device</code> </p> </li> <li> <p> <code>link</code> </p> </li> <li> <p> <code>peering</code> </p> </li> <li> <p> <code>site</code> </p> </li> </ul> <p>The following are the supported resource types for Amazon VPC:</p> <ul> <li> <p> <code>customer-gateway</code> </p> </li> <li> <p> <code>transit-gateway</code> </p> </li> <li> <p> <code>transit-gateway-attachment</code> </p> </li> <li> <p> <code>transit-gateway-connect-peer</code> </p> </li> <li> <p> <code>transit-gateway-route-table</code> </p> </li> <li> <p> <code>vpn-connection</code> </p> </li> </ul>
            resource_arn (str, optional): <p>The ARN of the resource.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_network_resources_request.GetNetworkResourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_network_resources_response.GetNetworkResourcesResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_network_resources

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_network_resources.async_get_network_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetNetworkResources")
        )
        input_: capo_networkmanager.types.get_network_resources_request.GetNetworkResourcesRequest = {
            "global_network_id": global_network_id
        }
        if core_network_id is not None:
            input_["core_network_id"] = core_network_id
        if registered_gateway_arn is not None:
            input_["registered_gateway_arn"] = registered_gateway_arn
        if aws_region is not None:
            input_["aws_region"] = aws_region
        if account_id is not None:
            input_["account_id"] = account_id
        if resource_type is not None:
            input_["resource_type"] = resource_type
        if resource_arn is not None:
            input_["resource_arn"] = resource_arn
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_network_resources(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        core_network_id: Optional[
            "capo_networkmanager.types.core_network_id.CoreNetworkId"
        ] = None,
        registered_gateway_arn: Optional[
            "capo_networkmanager.types.resource_arn.ResourceArn"
        ] = None,
        aws_region: Optional[
            "capo_networkmanager.types.external_region_code.ExternalRegionCode"
        ] = None,
        account_id: Optional[
            "capo_networkmanager.types.aws_account_id.AWSAccountId"
        ] = None,
        resource_type: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        resource_arn: Optional[
            "capo_networkmanager.types.resource_arn.ResourceArn"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.network_resource.NetworkResource]":
        _token = next_token
        while True:
            _response = await self.get_network_resources(
                config_overrides=config_overrides,
                global_network_id=global_network_id,
                core_network_id=core_network_id,
                registered_gateway_arn=registered_gateway_arn,
                aws_region=aws_region,
                account_id=account_id,
                resource_type=resource_type,
                resource_arn=resource_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("network_resources",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_network_routes(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        route_table_identifier: "capo_networkmanager.types.route_table_identifier.RouteTableIdentifier",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        exact_cidr_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        longest_prefix_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        subnet_of_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        supernet_of_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        prefix_list_ids: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        states: Optional[
            "capo_networkmanager.types.route_state_list.RouteStateList"
        ] = None,
        types: Optional[
            "capo_networkmanager.types.route_type_list.RouteTypeList"
        ] = None,
        destination_filters: Optional[
            "capo_networkmanager.types.filter_map.FilterMap"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> (
        "capo_networkmanager.types.get_network_routes_response.GetNetworkRoutesResponse"
    ):
        """<p>Gets the network routes of the specified global network.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            route_table_identifier (capo_networkmanager.types.route_table_identifier.RouteTableIdentifier): <p>The ID of the route table.</p>
            exact_cidr_matches (list[str], optional): <p>An exact CIDR block.</p>
            longest_prefix_matches (list[str], optional): <p>The most specific route that matches the traffic (longest prefix match).</p>
            subnet_of_matches (list[str], optional): <p>The routes with a subnet that match the specified CIDR filter.</p>
            supernet_of_matches (list[str], optional): <p>The routes with a CIDR that encompasses the CIDR filter. Example: If you specify 10.0.1.0/30, then the result returns 10.0.1.0/29.</p>
            prefix_list_ids (list[str], optional): <p>The IDs of the prefix lists.</p>
            states (list[capo_networkmanager.types.route_state.RouteState], optional): <p>The route states.</p>
            types (list[capo_networkmanager.types.route_type.RouteType], optional): <p>The route types.</p>
            destination_filters (dict[str, list[str]], optional): <p>Filter by route table destination. Possible Values: TRANSIT_GATEWAY_ATTACHMENT_ID, RESOURCE_ID, or RESOURCE_TYPE.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_network_routes_request.GetNetworkRoutesRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_network_routes_response.GetNetworkRoutesResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_network_routes

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_network_routes.async_get_network_routes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetNetworkRoutes")
        )
        input_: capo_networkmanager.types.get_network_routes_request.GetNetworkRoutesRequest = {
            "global_network_id": global_network_id,
            "route_table_identifier": route_table_identifier,
        }
        if exact_cidr_matches is not None:
            input_["exact_cidr_matches"] = exact_cidr_matches
        if longest_prefix_matches is not None:
            input_["longest_prefix_matches"] = longest_prefix_matches
        if subnet_of_matches is not None:
            input_["subnet_of_matches"] = subnet_of_matches
        if supernet_of_matches is not None:
            input_["supernet_of_matches"] = supernet_of_matches
        if prefix_list_ids is not None:
            input_["prefix_list_ids"] = prefix_list_ids
        if states is not None:
            input_["states"] = states
        if types is not None:
            input_["types"] = types
        if destination_filters is not None:
            input_["destination_filters"] = destination_filters
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_network_routes(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        route_table_identifier: "capo_networkmanager.types.route_table_identifier.RouteTableIdentifier",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        exact_cidr_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        longest_prefix_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        subnet_of_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        supernet_of_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        prefix_list_ids: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        states: Optional[
            "capo_networkmanager.types.route_state_list.RouteStateList"
        ] = None,
        types: Optional[
            "capo_networkmanager.types.route_type_list.RouteTypeList"
        ] = None,
        destination_filters: Optional[
            "capo_networkmanager.types.filter_map.FilterMap"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.network_route.NetworkRoute]":
        _token = next_token
        while True:
            _response = await self.get_network_routes(
                config_overrides=config_overrides,
                global_network_id=global_network_id,
                route_table_identifier=route_table_identifier,
                exact_cidr_matches=exact_cidr_matches,
                longest_prefix_matches=longest_prefix_matches,
                subnet_of_matches=subnet_of_matches,
                supernet_of_matches=supernet_of_matches,
                prefix_list_ids=prefix_list_ids,
                states=states,
                types=types,
                destination_filters=destination_filters,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("network_routes",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_network_scope(
        self,
        *,
        network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.get_network_scope_response.GetNetworkScopeResponse":
        """<p>Returns information about a network scope.</p>

        Args:
            network_scope_id (str): <p>The ID of the network scope to describe.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Getting a network scope

            >>> await client.get_network_scope(network_scope_id='network-scope-0123456789abcdef0')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_network_scope_request.GetNetworkScopeRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_network_scope_response.GetNetworkScopeResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_network_scope

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_network_scope.async_get_network_scope(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetNetworkScope")
        )
        input_: capo_networkmanager.types.get_network_scope_request.GetNetworkScopeRequest = {
            "network_scope_id": network_scope_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_network_telemetry(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        core_network_id: Optional[
            "capo_networkmanager.types.core_network_id.CoreNetworkId"
        ] = None,
        registered_gateway_arn: Optional[
            "capo_networkmanager.types.resource_arn.ResourceArn"
        ] = None,
        aws_region: Optional[
            "capo_networkmanager.types.external_region_code.ExternalRegionCode"
        ] = None,
        account_id: Optional[
            "capo_networkmanager.types.aws_account_id.AWSAccountId"
        ] = None,
        resource_type: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        resource_arn: Optional[
            "capo_networkmanager.types.resource_arn.ResourceArn"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.get_network_telemetry_response.GetNetworkTelemetryResponse":
        """<p>Gets the network telemetry of the specified global network.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            core_network_id (str, optional): <p>The ID of a core network.</p>
            registered_gateway_arn (str, optional): <p>The ARN of the gateway.</p>
            aws_region (str, optional): <p>The Amazon Web Services Region.</p>
            account_id (str, optional): <p>The Amazon Web Services account ID.</p>
            resource_type (str, optional): <p>The resource type. The following are the supported resource types:</p> <ul> <li> <p> <code>connect-peer</code> </p> </li> <li> <p> <code>transit-gateway-connect-peer</code> </p> </li> <li> <p> <code>vpn-connection</code> </p> </li> </ul>
            resource_arn (str, optional): <p>The ARN of the resource.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_network_telemetry_request.GetNetworkTelemetryRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_network_telemetry_response.GetNetworkTelemetryResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_network_telemetry

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_network_telemetry.async_get_network_telemetry(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetNetworkTelemetry")
        )
        input_: capo_networkmanager.types.get_network_telemetry_request.GetNetworkTelemetryRequest = {
            "global_network_id": global_network_id
        }
        if core_network_id is not None:
            input_["core_network_id"] = core_network_id
        if registered_gateway_arn is not None:
            input_["registered_gateway_arn"] = registered_gateway_arn
        if aws_region is not None:
            input_["aws_region"] = aws_region
        if account_id is not None:
            input_["account_id"] = account_id
        if resource_type is not None:
            input_["resource_type"] = resource_type
        if resource_arn is not None:
            input_["resource_arn"] = resource_arn
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_network_telemetry(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        core_network_id: Optional[
            "capo_networkmanager.types.core_network_id.CoreNetworkId"
        ] = None,
        registered_gateway_arn: Optional[
            "capo_networkmanager.types.resource_arn.ResourceArn"
        ] = None,
        aws_region: Optional[
            "capo_networkmanager.types.external_region_code.ExternalRegionCode"
        ] = None,
        account_id: Optional[
            "capo_networkmanager.types.aws_account_id.AWSAccountId"
        ] = None,
        resource_type: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        resource_arn: Optional[
            "capo_networkmanager.types.resource_arn.ResourceArn"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.network_telemetry.NetworkTelemetry]":
        _token = next_token
        while True:
            _response = await self.get_network_telemetry(
                config_overrides=config_overrides,
                global_network_id=global_network_id,
                core_network_id=core_network_id,
                registered_gateway_arn=registered_gateway_arn,
                aws_region=aws_region,
                account_id=account_id,
                resource_type=resource_type,
                resource_arn=resource_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("network_telemetry",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_resource_policy(
        self,
        *,
        resource_arn: "capo_networkmanager.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.get_resource_policy_response.GetResourcePolicyResponse":
        """<p>Returns information about a resource policy.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_resource_policy_request.GetResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_resource_policy_response.GetResourcePolicyResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_resource_policy

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_resource_policy.async_get_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetResourcePolicy")
        )
        input_: capo_networkmanager.types.get_resource_policy_request.GetResourcePolicyRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_route_analysis(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        route_analysis_id: "capo_networkmanager.types.constrained_string.ConstrainedString",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> (
        "capo_networkmanager.types.get_route_analysis_response.GetRouteAnalysisResponse"
    ):
        """<p>Gets information about the specified route analysis.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            route_analysis_id (str): <p>The ID of the route analysis.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_route_analysis_request.GetRouteAnalysisRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_route_analysis_response.GetRouteAnalysisResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_route_analysis

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_route_analysis.async_get_route_analysis(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRouteAnalysis")
        )
        input_: capo_networkmanager.types.get_route_analysis_request.GetRouteAnalysisRequest = {
            "global_network_id": global_network_id,
            "route_analysis_id": route_analysis_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_sites(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        site_ids: Optional["capo_networkmanager.types.site_id_list.SiteIdList"] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.get_sites_response.GetSitesResponse":
        """<p>Gets information about one or more of your sites in a global network.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            site_ids (list[str], optional): <p>One or more site IDs. The maximum is 10.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_sites_request.GetSitesRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_sites_response.GetSitesResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_sites

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_sites.async_get_sites(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_networkmanager.types.get_sites_response.GetSitesResponse",
        ) -> dict[str, Any]:
            import capo_networkmanager.types.get_sites_response

            return capo_networkmanager.types.get_sites_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSites", redact_output=_redact_output)
        )
        input_: capo_networkmanager.types.get_sites_request.GetSitesRequest = {
            "global_network_id": global_network_id
        }
        if site_ids is not None:
            input_["site_ids"] = site_ids
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_sites(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        site_ids: Optional["capo_networkmanager.types.site_id_list.SiteIdList"] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.site.Site]":
        _token = next_token
        while True:
            _response = await self.get_sites(
                config_overrides=config_overrides,
                global_network_id=global_network_id,
                site_ids=site_ids,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("sites",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_site_to_site_vpn_attachment(
        self,
        *,
        attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.get_site_to_site_vpn_attachment_response.GetSiteToSiteVpnAttachmentResponse":
        """<p>Returns information about a site-to-site VPN attachment.</p>

        Args:
            attachment_id (str): <p>The ID of the attachment.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_site_to_site_vpn_attachment_request.GetSiteToSiteVpnAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_site_to_site_vpn_attachment_response.GetSiteToSiteVpnAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_site_to_site_vpn_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_site_to_site_vpn_attachment.async_get_site_to_site_vpn_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSiteToSiteVpnAttachment")
        )
        input_: capo_networkmanager.types.get_site_to_site_vpn_attachment_request.GetSiteToSiteVpnAttachmentRequest = {
            "attachment_id": attachment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_sse_connect(
        self,
        *,
        sse_connect_id: "capo_networkmanager.types.sse_connect_id.SseConnectId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.get_sse_connect_response.GetSseConnectResponse":
        """<p>Returns information about an SSE connect, including its state, link status, Regions, and peer health.</p>

        Args:
            sse_connect_id (str): <p>The ID of the SSE connect.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get an SSE connect
            The following example returns an SSE connect that is linked to the SSE provider and has an attachment in aa-example-1.

            >>> await client.get_sse_connect(sse_connect_id='sse-connect-1234567890abcdef0')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_sse_connect_request.GetSseConnectRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_sse_connect_response.GetSseConnectResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_sse_connect

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_sse_connect.async_get_sse_connect(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSseConnect")
        )
        input_: capo_networkmanager.types.get_sse_connect_request.GetSseConnectRequest = {
            "sse_connect_id": sse_connect_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_sse_connect_attachment(
        self,
        *,
        attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.get_sse_connect_attachment_response.GetSseConnectAttachmentResponse":
        """<p>Returns information about an attachment between an SSE connect and a Cloud WAN core network.</p>

        Args:
            attachment_id (str): <p>The ID of the attachment.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get an SSE connect core network attachment
            The following example returns an attachment between an SSE connect and a Cloud WAN core network.

            >>> await client.get_sse_connect_attachment(attachment_id='attachment-1234567890abcdef0')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_sse_connect_attachment_request.GetSseConnectAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_sse_connect_attachment_response.GetSseConnectAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_sse_connect_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_sse_connect_attachment.async_get_sse_connect_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSseConnectAttachment")
        )
        input_: capo_networkmanager.types.get_sse_connect_attachment_request.GetSseConnectAttachmentRequest = {
            "attachment_id": attachment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_sse_connect_routes(
        self,
        *,
        sse_connect_id: "capo_networkmanager.types.sse_connect_id.SseConnectId",
        region_name: "capo_networkmanager.types.external_region_code.ExternalRegionCode",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
        destination_filters: Optional[
            "capo_networkmanager.types.sse_connect_route_destination_filter_map.SseConnectRouteDestinationFilterMap"
        ] = None,
        exact_cidr_matches: Optional[
            "capo_networkmanager.types.sse_connect_route_cidr_match_list.SseConnectRouteCidrMatchList"
        ] = None,
    ) -> "capo_networkmanager.types.get_sse_connect_routes_response.GetSseConnectRoutesResponse":
        """<p>Lists the routes of an SSE connect in a Region. You can filter the routes by destination CIDR block or by route destination. Results are paginated. Use the <code>NextToken</code> parameter to retrieve additional results.</p>

        Args:
            sse_connect_id (str): <p>The ID of the SSE connect.</p>
            region_name (str): <p>The Region to return routes for. The Region must be one of the Regions of the SSE connect or a Region where the SSE connect has an attachment.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>
            destination_filters (dict[str, list[str]], optional): <p>Filters the routes by route destination. A route matches a filter if any of its destinations has one of the filter values. If you specify more than one filter, a route must match all of them. The following filters are supported:</p> <ul> <li> <p> <code>sse-connect-transit-gateway-attachment-id</code> – The ID of an SSE connect transit gateway attachment.</p> </li> <li> <p> <code>sse-connect-core-network-attachment-id</code> – The ID of an SSE connect core network attachment.</p> </li> <li> <p> <code>sse-region</code> – The Region of the SSE provider destination.</p> </li> <li> <p> <code>sse-vendor</code> – The SSE provider of the destination.</p> </li> <li> <p> <code>sse-route-type</code> – The type of SSE provider route, <code>DEFAULT</code> or <code>SNAT</code>.</p> </li> </ul>
            exact_cidr_matches (list[str], optional): <p>Returns only the routes whose destination CIDR block exactly matches one of these CIDR blocks.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get the routes of an SSE connect
            The following example returns the routes of an SSE connect in aa-example-1. Traffic from the attached network uses the default route to reach the SSE provider. Traffic from the SSE provider uses the 10.0.0.0/16 route to reach the attached transit gateway.

            >>> await client.get_sse_connect_routes(sse_connect_id='sse-connect-1234567890abcdef0', region_name='aa-example-1')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_sse_connect_routes_request.GetSseConnectRoutesRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_sse_connect_routes_response.GetSseConnectRoutesResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_sse_connect_routes

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_sse_connect_routes.async_get_sse_connect_routes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSseConnectRoutes")
        )
        input_: capo_networkmanager.types.get_sse_connect_routes_request.GetSseConnectRoutesRequest = {
            "sse_connect_id": sse_connect_id,
            "region_name": region_name,
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if destination_filters is not None:
            input_["destination_filters"] = destination_filters
        if exact_cidr_matches is not None:
            input_["exact_cidr_matches"] = exact_cidr_matches

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_sse_connect_routes(
        self,
        *,
        sse_connect_id: "capo_networkmanager.types.sse_connect_id.SseConnectId",
        region_name: "capo_networkmanager.types.external_region_code.ExternalRegionCode",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
        destination_filters: Optional[
            "capo_networkmanager.types.sse_connect_route_destination_filter_map.SseConnectRouteDestinationFilterMap"
        ] = None,
        exact_cidr_matches: Optional[
            "capo_networkmanager.types.sse_connect_route_cidr_match_list.SseConnectRouteCidrMatchList"
        ] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.sse_connect_route.SseConnectRoute]":
        _token = next_token
        while True:
            _response = await self.get_sse_connect_routes(
                config_overrides=config_overrides,
                sse_connect_id=sse_connect_id,
                region_name=region_name,
                max_results=max_results,
                next_token=_token,
                destination_filters=destination_filters,
                exact_cidr_matches=exact_cidr_matches,
            )
            _page = _resolve_path(_response, ("routes",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_sse_connect_transit_gateway_attachment(
        self,
        *,
        sse_connect_transit_gateway_attachment_id: "capo_networkmanager.types.sse_connect_transit_gateway_attachment_id.SseConnectTransitGatewayAttachmentId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.get_sse_connect_transit_gateway_attachment_response.GetSseConnectTransitGatewayAttachmentResponse":
        """<p>Returns information about an SSE connect transit gateway attachment, including the ID of the underlying transit gateway attachment.</p>

        Args:
            sse_connect_transit_gateway_attachment_id (str): <p>The ID of the SSE connect transit gateway attachment.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get an SSE connect transit gateway attachment
            The following example returns an SSE connect transit gateway attachment that is waiting for the transit gateway owner to accept it.

            >>> await client.get_sse_connect_transit_gateway_attachment(sse_connect_transit_gateway_attachment_id='sse-connect-tgw-attach-1234567890abcdef0')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_sse_connect_transit_gateway_attachment_request.GetSseConnectTransitGatewayAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_sse_connect_transit_gateway_attachment_response.GetSseConnectTransitGatewayAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_sse_connect_transit_gateway_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_sse_connect_transit_gateway_attachment.async_get_sse_connect_transit_gateway_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSseConnectTransitGatewayAttachment")
        )
        input_: capo_networkmanager.types.get_sse_connect_transit_gateway_attachment_request.GetSseConnectTransitGatewayAttachmentRequest = {
            "sse_connect_transit_gateway_attachment_id": sse_connect_transit_gateway_attachment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_transit_gateway_connect_peer_associations(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        transit_gateway_connect_peer_arns: Optional[
            "capo_networkmanager.types.transit_gateway_connect_peer_arn_list.TransitGatewayConnectPeerArnList"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.get_transit_gateway_connect_peer_associations_response.GetTransitGatewayConnectPeerAssociationsResponse":
        """<p>Gets information about one or more of your transit gateway Connect peer associations in a global network.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            transit_gateway_connect_peer_arns (list[str], optional): <p>One or more transit gateway Connect peer Amazon Resource Names (ARNs).</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_transit_gateway_connect_peer_associations_request.GetTransitGatewayConnectPeerAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_transit_gateway_connect_peer_associations_response.GetTransitGatewayConnectPeerAssociationsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_transit_gateway_connect_peer_associations

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_transit_gateway_connect_peer_associations.async_get_transit_gateway_connect_peer_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetTransitGatewayConnectPeerAssociations"),
        )
        input_: capo_networkmanager.types.get_transit_gateway_connect_peer_associations_request.GetTransitGatewayConnectPeerAssociationsRequest = {
            "global_network_id": global_network_id
        }
        if transit_gateway_connect_peer_arns is not None:
            input_["transit_gateway_connect_peer_arns"] = (
                transit_gateway_connect_peer_arns
            )
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_transit_gateway_connect_peer_associations(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        transit_gateway_connect_peer_arns: Optional[
            "capo_networkmanager.types.transit_gateway_connect_peer_arn_list.TransitGatewayConnectPeerArnList"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.transit_gateway_connect_peer_association.TransitGatewayConnectPeerAssociation]":
        _token = next_token
        while True:
            _response = await self.get_transit_gateway_connect_peer_associations(
                config_overrides=config_overrides,
                global_network_id=global_network_id,
                transit_gateway_connect_peer_arns=transit_gateway_connect_peer_arns,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(
                _response, ("transit_gateway_connect_peer_associations",)
            )
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_transit_gateway_peering(
        self,
        *,
        peering_id: "capo_networkmanager.types.peering_id.PeeringId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.get_transit_gateway_peering_response.GetTransitGatewayPeeringResponse":
        """<p>Returns information about a transit gateway peer.</p>

        Args:
            peering_id (str): <p>The ID of the peering request.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_transit_gateway_peering_request.GetTransitGatewayPeeringRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_transit_gateway_peering_response.GetTransitGatewayPeeringResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_transit_gateway_peering

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_transit_gateway_peering.async_get_transit_gateway_peering(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTransitGatewayPeering")
        )
        input_: capo_networkmanager.types.get_transit_gateway_peering_request.GetTransitGatewayPeeringRequest = {
            "peering_id": peering_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_transit_gateway_registrations(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        transit_gateway_arns: Optional[
            "capo_networkmanager.types.transit_gateway_arn_list.TransitGatewayArnList"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.get_transit_gateway_registrations_response.GetTransitGatewayRegistrationsResponse":
        """<p>Gets information about the transit gateway registrations in a specified global network.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            transit_gateway_arns (list[str], optional): <p>The Amazon Resource Names (ARNs) of one or more transit gateways. The maximum is 10.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_transit_gateway_registrations_request.GetTransitGatewayRegistrationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_transit_gateway_registrations_response.GetTransitGatewayRegistrationsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_transit_gateway_registrations

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_transit_gateway_registrations.async_get_transit_gateway_registrations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTransitGatewayRegistrations")
        )
        input_: capo_networkmanager.types.get_transit_gateway_registrations_request.GetTransitGatewayRegistrationsRequest = {
            "global_network_id": global_network_id
        }
        if transit_gateway_arns is not None:
            input_["transit_gateway_arns"] = transit_gateway_arns
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_transit_gateway_registrations(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        transit_gateway_arns: Optional[
            "capo_networkmanager.types.transit_gateway_arn_list.TransitGatewayArnList"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.transit_gateway_registration.TransitGatewayRegistration]":
        _token = next_token
        while True:
            _response = await self.get_transit_gateway_registrations(
                config_overrides=config_overrides,
                global_network_id=global_network_id,
                transit_gateway_arns=transit_gateway_arns,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("transit_gateway_registrations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_transit_gateway_route_table_attachment(
        self,
        *,
        attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.get_transit_gateway_route_table_attachment_response.GetTransitGatewayRouteTableAttachmentResponse":
        """<p>Returns information about a transit gateway route table attachment.</p>

        Args:
            attachment_id (str): <p>The ID of the transit gateway route table attachment.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_transit_gateway_route_table_attachment_request.GetTransitGatewayRouteTableAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_transit_gateway_route_table_attachment_response.GetTransitGatewayRouteTableAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_transit_gateway_route_table_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_transit_gateway_route_table_attachment.async_get_transit_gateway_route_table_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTransitGatewayRouteTableAttachment")
        )
        input_: capo_networkmanager.types.get_transit_gateway_route_table_attachment_request.GetTransitGatewayRouteTableAttachmentRequest = {
            "attachment_id": attachment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_vpc_attachment(
        self,
        *,
        attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> (
        "capo_networkmanager.types.get_vpc_attachment_response.GetVpcAttachmentResponse"
    ):
        """<p>Returns information about a VPC attachment.</p>

        Args:
            attachment_id (str): <p>The ID of the attachment.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.get_vpc_attachment_request.GetVpcAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.get_vpc_attachment_response.GetVpcAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.get_vpc_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.get_vpc_attachment.async_get_vpc_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetVpcAttachment")
        )
        input_: capo_networkmanager.types.get_vpc_attachment_request.GetVpcAttachmentRequest = {
            "attachment_id": attachment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_attachment_nat_configurations(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        core_network_id: Optional[
            "capo_networkmanager.types.core_network_id.CoreNetworkId"
        ] = None,
        attachment_id: Optional[
            "capo_networkmanager.types.attachment_id.AttachmentId"
        ] = None,
        filters: Optional["capo_networkmanager.types.filter_map.FilterMap"] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_attachment_nat_configurations_response.ListAttachmentNatConfigurationsResponse":
        """<p>Returns the NAT configurations of core network attachments. You must specify either a core network ID or an attachment ID. Only the core network owner can list NAT configurations.</p>

        Args:
            core_network_id (str, optional): <p>The ID of a core network. Returns the NAT configurations of attachments in the core network that support NAT.</p>
            attachment_id (str, optional): <p>The ID of an attachment. Returns the NAT configuration of the specified attachment. If you specify both an attachment ID and a core network ID, the attachment ID is used.</p>
            filters (dict[str, list[str]], optional): <p>The filters to apply to the results. Values for the same filter are joined with OR, and different filters are joined with AND. You can specify up to 10 filter values in total. The following filters are supported:</p> <ul> <li> <p> <code>nat-gateway-support</code>: The state of NAT gateway support on the attachment, for example <code>ENABLED</code>.</p> </li> <li> <p> <code>nat-system-route-support</code>: Whether system routes are installed for the attachment, <code>true</code> or <code>false</code>.</p> </li> <li> <p> <code>rule-number</code>: The rule number of a NAT rule.</p> </li> <li> <p> <code>match-source-cidr</code>: The source CIDR block of a NAT rule. The value must exactly match the CIDR block of the rule.</p> </li> <li> <p> <code>nat-cidr</code>: The NAT CIDR block of a NAT rule. The value must exactly match the CIDR block of the rule.</p> </li> <li> <p> <code>nat-rule-state</code>: The state of a NAT rule, for example <code>ACTIVATED</code>.</p> </li> </ul>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_attachment_nat_configurations_request.ListAttachmentNatConfigurationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_attachment_nat_configurations_response.ListAttachmentNatConfigurationsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_attachment_nat_configurations

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_attachment_nat_configurations.async_list_attachment_nat_configurations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAttachmentNatConfigurations")
        )
        input_: capo_networkmanager.types.list_attachment_nat_configurations_request.ListAttachmentNatConfigurationsRequest = {}
        if core_network_id is not None:
            input_["core_network_id"] = core_network_id
        if attachment_id is not None:
            input_["attachment_id"] = attachment_id
        if filters is not None:
            input_["filters"] = filters
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_attachment_nat_configurations(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        core_network_id: Optional[
            "capo_networkmanager.types.core_network_id.CoreNetworkId"
        ] = None,
        attachment_id: Optional[
            "capo_networkmanager.types.attachment_id.AttachmentId"
        ] = None,
        filters: Optional["capo_networkmanager.types.filter_map.FilterMap"] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.attachment_nat_configuration.AttachmentNatConfiguration]":
        _token = next_token
        while True:
            _response = await self.list_attachment_nat_configurations(
                config_overrides=config_overrides,
                core_network_id=core_network_id,
                attachment_id=attachment_id,
                filters=filters,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("attachment_nat_configurations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_attachment_routing_policy_associations(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        attachment_id: Optional[
            "capo_networkmanager.types.attachment_id.AttachmentId"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_attachment_routing_policy_associations_response.ListAttachmentRoutingPolicyAssociationsResponse":
        """<p>Lists the routing policy associations for attachments in a core network.</p>

        Args:
            core_network_id (str): <p>The ID of the core network to list attachment routing policy associations for.</p>
            attachment_id (str, optional): <p>The ID of a specific attachment to filter the routing policy associations.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single page.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_attachment_routing_policy_associations_request.ListAttachmentRoutingPolicyAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_attachment_routing_policy_associations_response.ListAttachmentRoutingPolicyAssociationsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_attachment_routing_policy_associations

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_attachment_routing_policy_associations.async_list_attachment_routing_policy_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListAttachmentRoutingPolicyAssociations"),
        )
        input_: capo_networkmanager.types.list_attachment_routing_policy_associations_request.ListAttachmentRoutingPolicyAssociationsRequest = {
            "core_network_id": core_network_id
        }
        if attachment_id is not None:
            input_["attachment_id"] = attachment_id
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_attachment_routing_policy_associations(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        attachment_id: Optional[
            "capo_networkmanager.types.attachment_id.AttachmentId"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.attachment_routing_policy_association_summary.AttachmentRoutingPolicyAssociationSummary]":
        _token = next_token
        while True:
            _response = await self.list_attachment_routing_policy_associations(
                config_overrides=config_overrides,
                core_network_id=core_network_id,
                attachment_id=attachment_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(
                _response, ("attachment_routing_policy_associations",)
            )
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_attachments(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        core_network_id: Optional[
            "capo_networkmanager.types.core_network_id.CoreNetworkId"
        ] = None,
        attachment_type: Optional[
            "capo_networkmanager.types.attachment_type.AttachmentType"
        ] = None,
        edge_location: Optional[
            "capo_networkmanager.types.external_region_code.ExternalRegionCode"
        ] = None,
        state: Optional[
            "capo_networkmanager.types.attachment_state.AttachmentState"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_attachments_response.ListAttachmentsResponse":
        """<p>Returns a list of core network attachments.</p>

        Args:
            core_network_id (str, optional): <p>The ID of a core network.</p>
            attachment_type (capo_networkmanager.types.attachment_type.AttachmentType, optional): <p>The type of attachment.</p>
            edge_location (str, optional): <p>The Region where the edge is located.</p>
            state (capo_networkmanager.types.attachment_state.AttachmentState, optional): <p>The state of the attachment.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_attachments_request.ListAttachmentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_attachments_response.ListAttachmentsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_attachments

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_attachments.async_list_attachments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAttachments")
        )
        input_: capo_networkmanager.types.list_attachments_request.ListAttachmentsRequest = {}
        if core_network_id is not None:
            input_["core_network_id"] = core_network_id
        if attachment_type is not None:
            input_["attachment_type"] = attachment_type
        if edge_location is not None:
            input_["edge_location"] = edge_location
        if state is not None:
            input_["state"] = state
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_attachments(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        core_network_id: Optional[
            "capo_networkmanager.types.core_network_id.CoreNetworkId"
        ] = None,
        attachment_type: Optional[
            "capo_networkmanager.types.attachment_type.AttachmentType"
        ] = None,
        edge_location: Optional[
            "capo_networkmanager.types.external_region_code.ExternalRegionCode"
        ] = None,
        state: Optional[
            "capo_networkmanager.types.attachment_state.AttachmentState"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.attachment.Attachment]":
        _token = next_token
        while True:
            _response = await self.list_attachments(
                config_overrides=config_overrides,
                core_network_id=core_network_id,
                attachment_type=attachment_type,
                edge_location=edge_location,
                state=state,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("attachments",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_connect_peers(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        core_network_id: Optional[
            "capo_networkmanager.types.core_network_id.CoreNetworkId"
        ] = None,
        connect_attachment_id: Optional[
            "capo_networkmanager.types.attachment_id.AttachmentId"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> (
        "capo_networkmanager.types.list_connect_peers_response.ListConnectPeersResponse"
    ):
        """<p>Returns a list of core network Connect peers.</p>

        Args:
            core_network_id (str, optional): <p>The ID of a core network.</p>
            connect_attachment_id (str, optional): <p>The ID of the attachment.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_connect_peers_request.ListConnectPeersRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_connect_peers_response.ListConnectPeersResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_connect_peers

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_connect_peers.async_list_connect_peers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListConnectPeers")
        )
        input_: capo_networkmanager.types.list_connect_peers_request.ListConnectPeersRequest = {}
        if core_network_id is not None:
            input_["core_network_id"] = core_network_id
        if connect_attachment_id is not None:
            input_["connect_attachment_id"] = connect_attachment_id
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_connect_peers(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        core_network_id: Optional[
            "capo_networkmanager.types.core_network_id.CoreNetworkId"
        ] = None,
        connect_attachment_id: Optional[
            "capo_networkmanager.types.attachment_id.AttachmentId"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.connect_peer_summary.ConnectPeerSummary]":
        _token = next_token
        while True:
            _response = await self.list_connect_peers(
                config_overrides=config_overrides,
                core_network_id=core_network_id,
                connect_attachment_id=connect_attachment_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("connect_peers",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_context_changes(
        self,
        *,
        context_store_id: "capo_networkmanager.types.context_store_id.ContextStoreId",
        from_version_id: "capo_networkmanager.types.constrained_string.ConstrainedString",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_context_changes_response.ListContextChangesResponse":
        """<p>Returns the context entries that were added to or removed from a context store after the specified version. The context store must be in the <code>AVAILABLE</code> state.</p>

        Args:
            context_store_id (str): <p>The ID of the context store.</p>
            from_version_id (str): <p>The version to return changes from. Specify a version returned by <code>ListContexts</code>, <code>GetContextVersion</code>, or the <code>ToVersionId</code> of a previous <code>ListContextChanges</code> request. If the version is no longer available, the request fails, and you must call <code>ListContexts</code> to get the current context entries.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_context_changes_request.ListContextChangesRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_context_changes_response.ListContextChangesResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_context_changes

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_context_changes.async_list_context_changes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListContextChanges")
        )
        input_: capo_networkmanager.types.list_context_changes_request.ListContextChangesRequest = {
            "context_store_id": context_store_id,
            "from_version_id": from_version_id,
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_context_changes(
        self,
        *,
        context_store_id: "capo_networkmanager.types.context_store_id.ContextStoreId",
        from_version_id: "capo_networkmanager.types.constrained_string.ConstrainedString",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.context_change.ContextChange]":
        _token = next_token
        while True:
            _response = await self.list_context_changes(
                config_overrides=config_overrides,
                context_store_id=context_store_id,
                from_version_id=from_version_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("context_changes",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_contexts(
        self,
        *,
        context_store_id: "capo_networkmanager.types.context_store_id.ContextStoreId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_contexts_response.ListContextsResponse":
        """<p>Returns the context entries of a context store, and the version of the context entries. To get the context entries that were added or removed after this version, specify the returned <code>VersionId</code> in a <code>ListContextChanges</code> request. The context store must be in the <code>AVAILABLE</code> state.</p>

        Args:
            context_store_id (str): <p>The ID of the context store.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_contexts_request.ListContextsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_contexts_response.ListContextsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_contexts

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_contexts.async_list_contexts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListContexts")
        )
        input_: capo_networkmanager.types.list_contexts_request.ListContextsRequest = {
            "context_store_id": context_store_id
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_contexts(
        self,
        *,
        context_store_id: "capo_networkmanager.types.context_store_id.ContextStoreId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.context_entry.ContextEntry]":
        _token = next_token
        while True:
            _response = await self.list_contexts(
                config_overrides=config_overrides,
                context_store_id=context_store_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("contexts",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_context_store_associations(
        self,
        *,
        context_store_id: "capo_networkmanager.types.context_store_id.ContextStoreId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_context_store_associations_response.ListContextStoreAssociationsResponse":
        """<p>Returns the transit gateway associations of a context store.</p>

        Args:
            context_store_id (str): <p>The ID of the context store.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_context_store_associations_request.ListContextStoreAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_context_store_associations_response.ListContextStoreAssociationsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_context_store_associations

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_context_store_associations.async_list_context_store_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListContextStoreAssociations")
        )
        input_: capo_networkmanager.types.list_context_store_associations_request.ListContextStoreAssociationsRequest = {
            "context_store_id": context_store_id
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_context_store_associations(
        self,
        *,
        context_store_id: "capo_networkmanager.types.context_store_id.ContextStoreId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.context_store_association.ContextStoreAssociation]":
        _token = next_token
        while True:
            _response = await self.list_context_store_associations(
                config_overrides=config_overrides,
                context_store_id=context_store_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("context_store_associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_context_stores(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        global_network_id: Optional[
            "capo_networkmanager.types.global_network_id.GlobalNetworkId"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_context_stores_response.ListContextStoresResponse":
        """<p>Returns the context stores in your account. You can optionally return only the context stores in a specific global network.</p>

        Args:
            global_network_id (str, optional): <p>The ID of a global network. If you specify this parameter, only the context stores in the global network are returned.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_context_stores_request.ListContextStoresRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_context_stores_response.ListContextStoresResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_context_stores

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_context_stores.async_list_context_stores(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListContextStores")
        )
        input_: capo_networkmanager.types.list_context_stores_request.ListContextStoresRequest = {}
        if global_network_id is not None:
            input_["global_network_id"] = global_network_id
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_context_stores(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        global_network_id: Optional[
            "capo_networkmanager.types.global_network_id.GlobalNetworkId"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.context_store.ContextStore]":
        _token = next_token
        while True:
            _response = await self.list_context_stores(
                config_overrides=config_overrides,
                global_network_id=global_network_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("context_stores",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_core_network_dry_run_routes(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        edge_location: "capo_networkmanager.types.external_region_code.ExternalRegionCode",
        policy_version_id: "capo_networkmanager.types.integer.Integer",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        segment_name: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        network_function_group_name: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        exact_cidr_matches: Optional[
            "capo_networkmanager.types.dry_run_route_filter_list.DryRunRouteFilterList"
        ] = None,
        longest_prefix_matches: Optional[
            "capo_networkmanager.types.dry_run_route_filter_list.DryRunRouteFilterList"
        ] = None,
        subnet_of_matches: Optional[
            "capo_networkmanager.types.dry_run_route_filter_list.DryRunRouteFilterList"
        ] = None,
        supernet_of_matches: Optional[
            "capo_networkmanager.types.dry_run_route_filter_list.DryRunRouteFilterList"
        ] = None,
        prefix_list_ids: Optional[
            "capo_networkmanager.types.dry_run_route_filter_list.DryRunRouteFilterList"
        ] = None,
        states: Optional[
            "capo_networkmanager.types.dry_run_route_state_list.DryRunRouteStateList"
        ] = None,
        types: Optional[
            "capo_networkmanager.types.dry_run_route_type_list.DryRunRouteTypeList"
        ] = None,
        destination_filters: Optional[
            "capo_networkmanager.types.dry_run_filter_map.DryRunFilterMap"
        ] = None,
        dry_run_change_states: Optional[
            "capo_networkmanager.types.dry_run_route_change_state_list.DryRunRouteChangeStateList"
        ] = None,
        is_overlapping_route: Optional[
            "capo_networkmanager.types.boolean.Boolean"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_core_network_dry_run_routes_response.ListCoreNetworkDryRunRoutesResponse":
        """<p>Returns the routes that a core network policy version produces in a segment or network function group at an edge location. Each route shows how it changes compared to the current routes of the core network.</p> <p>Before you call this operation, use <code>StartCoreNetworkPolicyDryRun</code> to start a dry run of the policy version, and wait for the dry run to reach the <code>AVAILABLE</code> state.</p>

        Args:
            core_network_id (str): <p>The ID of the core network.</p>
            edge_location (str): <p>The edge location to return routes for.</p>
            segment_name (str, optional): <p>The name of the segment to return routes for. You must specify either <code>SegmentName</code> or <code>NetworkFunctionGroupName</code>, but not both.</p>
            network_function_group_name (str, optional): <p>The name of the network function group to return routes for. You must specify either <code>SegmentName</code> or <code>NetworkFunctionGroupName</code>, but not both.</p>
            policy_version_id (int): <p>The ID of the policy version that the dry run was started for.</p>
            exact_cidr_matches (list[str], optional): <p>The Classless Inter-Domain Routing (CIDR) blocks that the routes must exactly match. You can specify up to 10 values.</p>
            longest_prefix_matches (list[str], optional): <p>The CIDR blocks for which to return the most specific route (longest prefix match). You can specify up to 10 values.</p>
            subnet_of_matches (list[str], optional): <p>The CIDR blocks that the CIDR blocks of the routes must be subnets of. You can specify up to 10 values.</p>
            supernet_of_matches (list[str], optional): <p>The CIDR blocks that the CIDR blocks of the routes must encompass. For example, if you specify 10.24.34.0/23, the results include 10.24.34.0/22. You can specify up to 10 values.</p>
            prefix_list_ids (list[str], optional): <p>The IDs of the prefix lists that the routes must belong to. You can specify up to 10 values.</p>
            states (list[capo_networkmanager.types.route_state.RouteState], optional): <p>The states of the routes to return. You can specify up to 10 values.</p>
            types (list[capo_networkmanager.types.route_type.RouteType], optional): <p>The types of the routes to return. You can specify up to 10 values.</p>
            destination_filters (dict[str, list[str]], optional): <p>Filters the routes by destination. Possible values: <code>TRANSIT_GATEWAY_ATTACHMENT_ID</code>, <code>RESOURCE_ID</code>, or <code>RESOURCE_TYPE</code>. You can specify up to 20 filters, with up to 20 values for each filter.</p>
            dry_run_change_states (list[capo_networkmanager.types.dry_run_change_state.DryRunChangeState], optional): <p>The change states that the routes must have. For a description of each change state, see <code>NetworkRoute$DryRunChangeState</code>.</p>
            is_overlapping_route (bool, optional): <p>Specifies whether to return only overlapping routes.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Listing the routes that a dry run adds to a segment

            >>> await client.list_core_network_dry_run_routes(core_network_id='core-network-0123456789abcdef0', edge_location='aa-example-1', segment_name='prod', policy_version_id=2, dry_run_change_states=['ADDED'], max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_core_network_dry_run_routes_request.ListCoreNetworkDryRunRoutesRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_core_network_dry_run_routes_response.ListCoreNetworkDryRunRoutesResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_core_network_dry_run_routes

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_core_network_dry_run_routes.async_list_core_network_dry_run_routes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCoreNetworkDryRunRoutes")
        )
        input_: capo_networkmanager.types.list_core_network_dry_run_routes_request.ListCoreNetworkDryRunRoutesRequest = {
            "core_network_id": core_network_id,
            "edge_location": edge_location,
            "policy_version_id": policy_version_id,
        }
        if segment_name is not None:
            input_["segment_name"] = segment_name
        if network_function_group_name is not None:
            input_["network_function_group_name"] = network_function_group_name
        if exact_cidr_matches is not None:
            input_["exact_cidr_matches"] = exact_cidr_matches
        if longest_prefix_matches is not None:
            input_["longest_prefix_matches"] = longest_prefix_matches
        if subnet_of_matches is not None:
            input_["subnet_of_matches"] = subnet_of_matches
        if supernet_of_matches is not None:
            input_["supernet_of_matches"] = supernet_of_matches
        if prefix_list_ids is not None:
            input_["prefix_list_ids"] = prefix_list_ids
        if states is not None:
            input_["states"] = states
        if types is not None:
            input_["types"] = types
        if destination_filters is not None:
            input_["destination_filters"] = destination_filters
        if dry_run_change_states is not None:
            input_["dry_run_change_states"] = dry_run_change_states
        if is_overlapping_route is not None:
            input_["is_overlapping_route"] = is_overlapping_route
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_core_network_dry_run_routes(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        edge_location: "capo_networkmanager.types.external_region_code.ExternalRegionCode",
        policy_version_id: "capo_networkmanager.types.integer.Integer",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        segment_name: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        network_function_group_name: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        exact_cidr_matches: Optional[
            "capo_networkmanager.types.dry_run_route_filter_list.DryRunRouteFilterList"
        ] = None,
        longest_prefix_matches: Optional[
            "capo_networkmanager.types.dry_run_route_filter_list.DryRunRouteFilterList"
        ] = None,
        subnet_of_matches: Optional[
            "capo_networkmanager.types.dry_run_route_filter_list.DryRunRouteFilterList"
        ] = None,
        supernet_of_matches: Optional[
            "capo_networkmanager.types.dry_run_route_filter_list.DryRunRouteFilterList"
        ] = None,
        prefix_list_ids: Optional[
            "capo_networkmanager.types.dry_run_route_filter_list.DryRunRouteFilterList"
        ] = None,
        states: Optional[
            "capo_networkmanager.types.dry_run_route_state_list.DryRunRouteStateList"
        ] = None,
        types: Optional[
            "capo_networkmanager.types.dry_run_route_type_list.DryRunRouteTypeList"
        ] = None,
        destination_filters: Optional[
            "capo_networkmanager.types.dry_run_filter_map.DryRunFilterMap"
        ] = None,
        dry_run_change_states: Optional[
            "capo_networkmanager.types.dry_run_route_change_state_list.DryRunRouteChangeStateList"
        ] = None,
        is_overlapping_route: Optional[
            "capo_networkmanager.types.boolean.Boolean"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.network_route.NetworkRoute]":
        _token = next_token
        while True:
            _response = await self.list_core_network_dry_run_routes(
                config_overrides=config_overrides,
                core_network_id=core_network_id,
                edge_location=edge_location,
                segment_name=segment_name,
                network_function_group_name=network_function_group_name,
                policy_version_id=policy_version_id,
                exact_cidr_matches=exact_cidr_matches,
                longest_prefix_matches=longest_prefix_matches,
                subnet_of_matches=subnet_of_matches,
                supernet_of_matches=supernet_of_matches,
                prefix_list_ids=prefix_list_ids,
                states=states,
                types=types,
                destination_filters=destination_filters,
                dry_run_change_states=dry_run_change_states,
                is_overlapping_route=is_overlapping_route,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("network_routes",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_core_network_policy_versions(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_core_network_policy_versions_response.ListCoreNetworkPolicyVersionsResponse":
        """<p>Returns a list of core network policy versions.</p>

        Args:
            core_network_id (str): <p>The ID of a core network.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_core_network_policy_versions_request.ListCoreNetworkPolicyVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_core_network_policy_versions_response.ListCoreNetworkPolicyVersionsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_core_network_policy_versions

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_core_network_policy_versions.async_list_core_network_policy_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCoreNetworkPolicyVersions")
        )
        input_: capo_networkmanager.types.list_core_network_policy_versions_request.ListCoreNetworkPolicyVersionsRequest = {
            "core_network_id": core_network_id
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_core_network_policy_versions(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.core_network_policy_version.CoreNetworkPolicyVersion]":
        _token = next_token
        while True:
            _response = await self.list_core_network_policy_versions(
                config_overrides=config_overrides,
                core_network_id=core_network_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("core_network_policy_versions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_core_network_prefix_list_associations(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        prefix_list_arn: Optional[
            "capo_networkmanager.types.prefix_list_arn.PrefixListArn"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_core_network_prefix_list_associations_response.ListCoreNetworkPrefixListAssociationsResponse":
        """<p>Lists the prefix list associations for a core network.</p>

        Args:
            core_network_id (str): <p>The ID of the core network to list prefix list associations for.</p>
            prefix_list_arn (str, optional): <p>The ARN of a specific prefix list to filter the associations.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single page.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_core_network_prefix_list_associations_request.ListCoreNetworkPrefixListAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_core_network_prefix_list_associations_response.ListCoreNetworkPrefixListAssociationsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_core_network_prefix_list_associations

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_core_network_prefix_list_associations.async_list_core_network_prefix_list_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCoreNetworkPrefixListAssociations")
        )
        input_: capo_networkmanager.types.list_core_network_prefix_list_associations_request.ListCoreNetworkPrefixListAssociationsRequest = {
            "core_network_id": core_network_id
        }
        if prefix_list_arn is not None:
            input_["prefix_list_arn"] = prefix_list_arn
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_core_network_prefix_list_associations(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        prefix_list_arn: Optional[
            "capo_networkmanager.types.prefix_list_arn.PrefixListArn"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.prefix_list_association.PrefixListAssociation]":
        _token = next_token
        while True:
            _response = await self.list_core_network_prefix_list_associations(
                config_overrides=config_overrides,
                core_network_id=core_network_id,
                prefix_list_arn=prefix_list_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("prefix_list_associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_core_network_routing_information(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        segment_name: "capo_networkmanager.types.constrained_string.ConstrainedString",
        edge_location: "capo_networkmanager.types.external_region_code.ExternalRegionCode",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        next_hop_filters: Optional[
            "capo_networkmanager.types.filter_map.FilterMap"
        ] = None,
        exact_prefix_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        longest_prefix_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        subnet_of_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        supernet_of_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        local_preference_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        exact_as_path_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        med_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        community_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_core_network_routing_information_response.ListCoreNetworkRoutingInformationResponse":
        """<p>Lists routing information for a core network, including routes and their attributes.</p>

        Args:
            core_network_id (str): <p>The ID of the core network to retrieve routing information for.</p>
            segment_name (str): <p>The name of the segment to filter routing information by.</p>
            edge_location (str): <p>The edge location to filter routing information by.</p>
            next_hop_filters (dict[str, list[str]], optional): <p>Filters to apply based on next hop information. Each filter value must exactly match the corresponding next hop value. Values for the same filter are joined with OR, and different filters are joined with AND. The following filters are supported:</p> <ul> <li> <p> <code>core-network-attachment-id</code>: The ID of the core network attachment for the next hop, for example <code>attachment-0123456789abcdef0</code>.</p> </li> <li> <p> <code>segment-name</code>: The name of the segment for the next hop.</p> </li> <li> <p> <code>edge-location</code>: The edge location for the next hop, for example <code>us-east-1</code>.</p> </li> <li> <p> <code>resource-id</code>: The ID of the resource for the next hop.</p> </li> <li> <p> <code>resource-type</code>: The type of resource for the next hop. The possible values are <code>vpc</code>, <code>vpn</code>, <code>connect-peer</code>, <code>direct-connect-gateway</code>, <code>transit-gateway-route-table</code>, <code>attachment</code>, and <code>blackhole</code>.</p> </li> <li> <p> <code>ip-address</code>: The IP address of the next hop. For a Site-to-Site VPN next hop, this is the outside IP address of the AWS side of the VPN tunnel. For a Connect peer next hop, this is the core network BGP address of the Connect peer. The value must be a single IPv4 or IPv6 address.</p> </li> </ul> <p>You can specify up to 10 filter values in total across <code>NextHopFilters</code> and the other match parameters in the request. Each filter value can be up to 256 characters.</p>
            exact_prefix_matches (list[str], optional): <p>Exact prefix values to match when filtering routing information.</p>
            longest_prefix_matches (list[str], optional): <p>Filters routing information based on the longest prefix that matches each provided IP address.</p>
            subnet_of_matches (list[str], optional): <p>Prefix values to filter routing information whose prefix is a subnet of the prefixes provided.</p>
            supernet_of_matches (list[str], optional): <p>Prefix values to filter routing information whose prefix is a supernet of the prefixes provided.</p>
            local_preference_matches (list[str], optional): <p>Local preference values to match when filtering routing information.</p>
            exact_as_path_matches (list[str], optional): <p>Exact AS path values to match when filtering routing information.</p>
            med_matches (list[str], optional): <p>Multi-Exit Discriminator (MED) values to match when filtering routing information.</p>
            community_matches (list[str], optional): <p>BGP community values to match when filtering routing information.</p>
            max_results (int, optional): <p>The maximum number of routing information entries to return in a single page.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_core_network_routing_information_request.ListCoreNetworkRoutingInformationRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_core_network_routing_information_response.ListCoreNetworkRoutingInformationResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_core_network_routing_information

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_core_network_routing_information.async_list_core_network_routing_information(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCoreNetworkRoutingInformation")
        )
        input_: capo_networkmanager.types.list_core_network_routing_information_request.ListCoreNetworkRoutingInformationRequest = {
            "core_network_id": core_network_id,
            "segment_name": segment_name,
            "edge_location": edge_location,
        }
        if next_hop_filters is not None:
            input_["next_hop_filters"] = next_hop_filters
        if exact_prefix_matches is not None:
            input_["exact_prefix_matches"] = exact_prefix_matches
        if longest_prefix_matches is not None:
            input_["longest_prefix_matches"] = longest_prefix_matches
        if subnet_of_matches is not None:
            input_["subnet_of_matches"] = subnet_of_matches
        if supernet_of_matches is not None:
            input_["supernet_of_matches"] = supernet_of_matches
        if local_preference_matches is not None:
            input_["local_preference_matches"] = local_preference_matches
        if exact_as_path_matches is not None:
            input_["exact_as_path_matches"] = exact_as_path_matches
        if med_matches is not None:
            input_["med_matches"] = med_matches
        if community_matches is not None:
            input_["community_matches"] = community_matches
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_core_network_routing_information(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        segment_name: "capo_networkmanager.types.constrained_string.ConstrainedString",
        edge_location: "capo_networkmanager.types.external_region_code.ExternalRegionCode",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        next_hop_filters: Optional[
            "capo_networkmanager.types.filter_map.FilterMap"
        ] = None,
        exact_prefix_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        longest_prefix_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        subnet_of_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        supernet_of_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        local_preference_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        exact_as_path_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        med_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        community_matches: Optional[
            "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.core_network_routing_information.CoreNetworkRoutingInformation]":
        _token = next_token
        while True:
            _response = await self.list_core_network_routing_information(
                config_overrides=config_overrides,
                core_network_id=core_network_id,
                segment_name=segment_name,
                edge_location=edge_location,
                next_hop_filters=next_hop_filters,
                exact_prefix_matches=exact_prefix_matches,
                longest_prefix_matches=longest_prefix_matches,
                subnet_of_matches=subnet_of_matches,
                supernet_of_matches=supernet_of_matches,
                local_preference_matches=local_preference_matches,
                exact_as_path_matches=exact_as_path_matches,
                med_matches=med_matches,
                community_matches=community_matches,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("core_network_routing_information",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_core_networks(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> (
        "capo_networkmanager.types.list_core_networks_response.ListCoreNetworksResponse"
    ):
        """<p>Returns a list of owned and shared core networks.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_core_networks_request.ListCoreNetworksRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_core_networks_response.ListCoreNetworksResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_core_networks

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_core_networks.async_list_core_networks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCoreNetworks")
        )
        input_: capo_networkmanager.types.list_core_networks_request.ListCoreNetworksRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_core_networks(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.core_network_summary.CoreNetworkSummary]":
        _token = next_token
        while True:
            _response = await self.list_core_networks(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("core_networks",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_network_scope_principals(
        self,
        *,
        network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        principals: Optional[
            "capo_networkmanager.types.principal_list.PrincipalList"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_network_scope_principals_response.ListNetworkScopePrincipalsResponse":
        """<p>Lists the principals associated with a network scope. Results are paginated. To get the next page of results, use <code>NextToken</code>.</p>

        Args:
            network_scope_id (str): <p>The ID of the network scope.</p>
            principals (list[str], optional): <p>The principals to return. Only principals that are associated with the network scope are returned, so a page can contain fewer than <code>MaxResults</code> principals and still include a <code>NextToken</code>. You can specify from 1 to 100 principals.</p>
            max_results (int, optional): <p>The maximum number of results to return. Valid values are from 1 to 500.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Listing the principals of a network scope

            >>> await client.list_network_scope_principals(network_scope_id='network-scope-0123456789abcdef0', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_network_scope_principals_request.ListNetworkScopePrincipalsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_network_scope_principals_response.ListNetworkScopePrincipalsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_network_scope_principals

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_network_scope_principals.async_list_network_scope_principals(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListNetworkScopePrincipals")
        )
        input_: capo_networkmanager.types.list_network_scope_principals_request.ListNetworkScopePrincipalsRequest = {
            "network_scope_id": network_scope_id
        }
        if principals is not None:
            input_["principals"] = principals
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_network_scope_principals(
        self,
        *,
        network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        principals: Optional[
            "capo_networkmanager.types.principal_list.PrincipalList"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.network_scope_principal.NetworkScopePrincipal]":
        _token = next_token
        while True:
            _response = await self.list_network_scope_principals(
                config_overrides=config_overrides,
                network_scope_id=network_scope_id,
                principals=principals,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("network_scope_principals",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_network_scopes(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_network_scopes_response.ListNetworkScopesResponse":
        """<p>Lists the network scopes owned by your AWS account in the current Region. Results are paginated. To get the next page of results, use <code>NextToken</code>.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return. Valid values are from 1 to 500.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Listing network scopes

            >>> await client.list_network_scopes(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_network_scopes_request.ListNetworkScopesRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_network_scopes_response.ListNetworkScopesResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_network_scopes

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_network_scopes.async_list_network_scopes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListNetworkScopes")
        )
        input_: capo_networkmanager.types.list_network_scopes_request.ListNetworkScopesRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_network_scopes(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.network_scope_summary.NetworkScopeSummary]":
        _token = next_token
        while True:
            _response = await self.list_network_scopes(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("network_scopes",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_organization_service_access_status(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_organization_service_access_status_response.ListOrganizationServiceAccessStatusResponse":
        """<p>Gets the status of the Service Linked Role (SLR) deployment for the accounts in a given Amazon Web Services Organization.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_organization_service_access_status_request.ListOrganizationServiceAccessStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_organization_service_access_status_response.ListOrganizationServiceAccessStatusResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_organization_service_access_status

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_organization_service_access_status.async_list_organization_service_access_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListOrganizationServiceAccessStatus")
        )
        input_: capo_networkmanager.types.list_organization_service_access_status_request.ListOrganizationServiceAccessStatusRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_peerings(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        core_network_id: Optional[
            "capo_networkmanager.types.core_network_id.CoreNetworkId"
        ] = None,
        peering_type: Optional[
            "capo_networkmanager.types.peering_type.PeeringType"
        ] = None,
        edge_location: Optional[
            "capo_networkmanager.types.external_region_code.ExternalRegionCode"
        ] = None,
        state: Optional["capo_networkmanager.types.peering_state.PeeringState"] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_peerings_response.ListPeeringsResponse":
        """<p>Lists the peerings for a core network.</p>

        Args:
            core_network_id (str, optional): <p>The ID of a core network.</p>
            peering_type (capo_networkmanager.types.peering_type.PeeringType, optional): <p>Returns a list of a peering requests.</p>
            edge_location (str, optional): <p>Returns a list edge locations for the </p>
            state (capo_networkmanager.types.peering_state.PeeringState, optional): <p>Returns a list of the peering request states.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_peerings_request.ListPeeringsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_peerings_response.ListPeeringsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_peerings

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_peerings.async_list_peerings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPeerings")
        )
        input_: capo_networkmanager.types.list_peerings_request.ListPeeringsRequest = {}
        if core_network_id is not None:
            input_["core_network_id"] = core_network_id
        if peering_type is not None:
            input_["peering_type"] = peering_type
        if edge_location is not None:
            input_["edge_location"] = edge_location
        if state is not None:
            input_["state"] = state
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_peerings(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        core_network_id: Optional[
            "capo_networkmanager.types.core_network_id.CoreNetworkId"
        ] = None,
        peering_type: Optional[
            "capo_networkmanager.types.peering_type.PeeringType"
        ] = None,
        edge_location: Optional[
            "capo_networkmanager.types.external_region_code.ExternalRegionCode"
        ] = None,
        state: Optional["capo_networkmanager.types.peering_state.PeeringState"] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.peering.Peering]":
        _token = next_token
        while True:
            _response = await self.list_peerings(
                config_overrides=config_overrides,
                core_network_id=core_network_id,
                peering_type=peering_type,
                edge_location=edge_location,
                state=state,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("peerings",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_sse_connects(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_sse_connects_response.ListSseConnectsResponse":
        """<p>Lists the SSE connects in your account. Results are paginated. Use the <code>NextToken</code> parameter to retrieve additional results.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list SSE connects
            The following example lists the SSE connects in your account.

            >>> await client.list_sse_connects()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_sse_connects_request.ListSseConnectsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_sse_connects_response.ListSseConnectsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_sse_connects

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_sse_connects.async_list_sse_connects(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSseConnects")
        )
        input_: capo_networkmanager.types.list_sse_connects_request.ListSseConnectsRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_sse_connects(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.sse_connect.SseConnect]":
        _token = next_token
        while True:
            _response = await self.list_sse_connects(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("sse_connects",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_sse_connect_transit_gateway_attachments(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        sse_connect_id: Optional[
            "capo_networkmanager.types.sse_connect_id.SseConnectId"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_sse_connect_transit_gateway_attachments_response.ListSseConnectTransitGatewayAttachmentsResponse":
        """<p>Lists the SSE connect transit gateway attachments in your account. You can return only the attachments of a specific SSE connect. Results are paginated. Use the <code>NextToken</code> parameter to retrieve additional results.</p>

        Args:
            sse_connect_id (str, optional): <p>The ID of an SSE connect. If you specify this parameter, only the attachments of this SSE connect are returned.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list the transit gateway attachments of an SSE connect
            The following example lists the transit gateway attachments of an SSE connect.

            >>> await client.list_sse_connect_transit_gateway_attachments(sse_connect_id='sse-connect-1234567890abcdef0')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_sse_connect_transit_gateway_attachments_request.ListSseConnectTransitGatewayAttachmentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_sse_connect_transit_gateway_attachments_response.ListSseConnectTransitGatewayAttachmentsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_sse_connect_transit_gateway_attachments

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_sse_connect_transit_gateway_attachments.async_list_sse_connect_transit_gateway_attachments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListSseConnectTransitGatewayAttachments"),
        )
        input_: capo_networkmanager.types.list_sse_connect_transit_gateway_attachments_request.ListSseConnectTransitGatewayAttachmentsRequest = {}
        if sse_connect_id is not None:
            input_["sse_connect_id"] = sse_connect_id
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_sse_connect_transit_gateway_attachments(
        self,
        *,
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        sse_connect_id: Optional[
            "capo_networkmanager.types.sse_connect_id.SseConnectId"
        ] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.sse_connect_transit_gateway_attachment.SseConnectTransitGatewayAttachment]":
        _token = next_token
        while True:
            _response = await self.list_sse_connect_transit_gateway_attachments(
                config_overrides=config_overrides,
                sse_connect_id=sse_connect_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(
                _response, ("sse_connect_transit_gateway_attachments",)
            )
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_sse_regions(
        self,
        *,
        sse_vendor: "capo_networkmanager.types.sse_vendor.SseVendor",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "capo_networkmanager.types.list_sse_regions_response.ListSSERegionsResponse":
        """<p>Lists the Regions where an SSE provider is available. You can specify these Regions when you create or update an SSE connect. Results are paginated. Use the <code>NextToken</code> parameter to retrieve additional results.</p>

        Args:
            sse_vendor (str): <p>The SSE provider.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The token for the next page of results.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list the Regions where an SSE provider is available
            The following example lists where an SSE provider is available.

            >>> await client.list_sse_regions(sse_vendor='PALO_ALTO')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_sse_regions_request.ListSSERegionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_sse_regions_response.ListSSERegionsResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_sse_regions

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_sse_regions.async_list_sse_regions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSSERegions")
        )
        input_: capo_networkmanager.types.list_sse_regions_request.ListSSERegionsRequest = {
            "sse_vendor": sse_vendor
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_sse_regions(
        self,
        *,
        sse_vendor: "capo_networkmanager.types.sse_vendor.SseVendor",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        max_results: Optional[
            "capo_networkmanager.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_networkmanager.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_networkmanager.types.external_region_code.ExternalRegionCode]":
        _token = next_token
        while True:
            _response = await self.list_sse_regions(
                config_overrides=config_overrides,
                sse_vendor=sse_vendor,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("regions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_networkmanager.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists the tags for a specified resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_networkmanager._operations.network_manager.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_networkmanager.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_attachment_routing_policy_label(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        routing_policy_label: "capo_networkmanager.types.constrained_string.ConstrainedString",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.put_attachment_routing_policy_label_response.PutAttachmentRoutingPolicyLabelResponse":
        """<p>Applies a routing policy label to an attachment for traffic routing decisions.</p>

        Args:
            core_network_id (str): <p>The ID of the core network containing the attachment.</p>
            attachment_id (str): <p>The ID of the attachment to apply the routing policy label to.</p>
            routing_policy_label (str): <p>The routing policy label to apply to the attachment.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.put_attachment_routing_policy_label_request.PutAttachmentRoutingPolicyLabelRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.put_attachment_routing_policy_label_response.PutAttachmentRoutingPolicyLabelResponse"
        ]:
            import capo_networkmanager._operations.network_manager.put_attachment_routing_policy_label

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.put_attachment_routing_policy_label.async_put_attachment_routing_policy_label(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutAttachmentRoutingPolicyLabel")
        )
        input_: capo_networkmanager.types.put_attachment_routing_policy_label_request.PutAttachmentRoutingPolicyLabelRequest = {
            "core_network_id": core_network_id,
            "attachment_id": attachment_id,
            "routing_policy_label": routing_policy_label,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_core_network_policy(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        policy_document: "capo_networkmanager.types.synthesized_json_core_network_policy_document.SynthesizedJsonCoreNetworkPolicyDocument",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        latest_version_id: Optional["capo_networkmanager.types.integer.Integer"] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.put_core_network_policy_response.PutCoreNetworkPolicyResponse":
        """<p>Creates a new, immutable version of a core network policy. A subsequent change set is created showing the differences between the LIVE policy and the submitted policy.</p>

        Args:
            core_network_id (str): <p>The ID of a core network.</p>
            policy_document (str): <p>The policy document.</p>
            description (str, optional): <p>a core network policy description.</p>
            latest_version_id (int, optional): <p>The ID of a core network policy. </p>
            client_token (str, optional): <p>The client token associated with the request.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.core_network_policy_exception.CoreNetworkPolicyException: <p>Describes a core network policy exception.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.put_core_network_policy_request.PutCoreNetworkPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.put_core_network_policy_response.PutCoreNetworkPolicyResponse"
        ]:
            import capo_networkmanager._operations.network_manager.put_core_network_policy

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.put_core_network_policy.async_put_core_network_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutCoreNetworkPolicy")
        )
        input_: capo_networkmanager.types.put_core_network_policy_request.PutCoreNetworkPolicyRequest = {
            "core_network_id": core_network_id,
            "policy_document": policy_document,
        }
        if description is not None:
            input_["description"] = description
        if latest_version_id is not None:
            input_["latest_version_id"] = latest_version_id
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_resource_policy(
        self,
        *,
        policy_document: "capo_networkmanager.types.synthesized_json_resource_policy_document.SynthesizedJsonResourcePolicyDocument",
        resource_arn: "capo_networkmanager.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.put_resource_policy_response.PutResourcePolicyResponse":
        """<p>Creates or updates a resource policy.</p>

        Args:
            policy_document (str): <p>The JSON resource policy document.</p>
            resource_arn (str): <p>The ARN of the resource policy. </p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.put_resource_policy_request.PutResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.put_resource_policy_response.PutResourcePolicyResponse"
        ]:
            import capo_networkmanager._operations.network_manager.put_resource_policy

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.put_resource_policy.async_put_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutResourcePolicy")
        )
        input_: capo_networkmanager.types.put_resource_policy_request.PutResourcePolicyRequest = {
            "policy_document": policy_document,
            "resource_arn": resource_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def register_transit_gateway(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        transit_gateway_arn: "capo_networkmanager.types.transit_gateway_arn.TransitGatewayArn",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.register_transit_gateway_response.RegisterTransitGatewayResponse":
        """<p>Registers a transit gateway in your global network. Not all Regions support transit gateways for global networks. For a list of the supported Regions, see <a href="https://docs.aws.amazon.com/network-manager/latest/tgwnm/what-are-global-networks.html#nm-available-regions">Region Availability</a> in the <i>Amazon Web Services Transit Gateways for Global Networks User Guide</i>. The transit gateway can be in any of the supported Amazon Web Services Regions, but it must be owned by the same Amazon Web Services account that owns the global network. You cannot register a transit gateway in more than one global network.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            transit_gateway_arn (str): <p>The Amazon Resource Name (ARN) of the transit gateway.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.register_transit_gateway_request.RegisterTransitGatewayRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.register_transit_gateway_response.RegisterTransitGatewayResponse"
        ]:
            import capo_networkmanager._operations.network_manager.register_transit_gateway

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.register_transit_gateway.async_register_transit_gateway(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RegisterTransitGateway")
        )
        input_: capo_networkmanager.types.register_transit_gateway_request.RegisterTransitGatewayRequest = {
            "global_network_id": global_network_id,
            "transit_gateway_arn": transit_gateway_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def reject_attachment(
        self,
        *,
        attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> (
        "capo_networkmanager.types.reject_attachment_response.RejectAttachmentResponse"
    ):
        """<p>Rejects a core network attachment request.</p>

        Args:
            attachment_id (str): <p>The ID of the attachment.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.reject_attachment_request.RejectAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.reject_attachment_response.RejectAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.reject_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.reject_attachment.async_reject_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RejectAttachment")
        )
        input_: capo_networkmanager.types.reject_attachment_request.RejectAttachmentRequest = {
            "attachment_id": attachment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def remove_attachment_routing_policy_label(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.remove_attachment_routing_policy_label_response.RemoveAttachmentRoutingPolicyLabelResponse":
        """<p>Removes a routing policy label from an attachment.</p>

        Args:
            core_network_id (str): <p>The ID of the core network containing the attachment.</p>
            attachment_id (str): <p>The ID of the attachment to remove the routing policy label from.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.remove_attachment_routing_policy_label_request.RemoveAttachmentRoutingPolicyLabelRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.remove_attachment_routing_policy_label_response.RemoveAttachmentRoutingPolicyLabelResponse"
        ]:
            import capo_networkmanager._operations.network_manager.remove_attachment_routing_policy_label

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.remove_attachment_routing_policy_label.async_remove_attachment_routing_policy_label(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RemoveAttachmentRoutingPolicyLabel")
        )
        input_: capo_networkmanager.types.remove_attachment_routing_policy_label_request.RemoveAttachmentRoutingPolicyLabelRequest = {
            "core_network_id": core_network_id,
            "attachment_id": attachment_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def restore_core_network_policy_version(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        policy_version_id: "capo_networkmanager.types.integer.Integer",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.restore_core_network_policy_version_response.RestoreCoreNetworkPolicyVersionResponse":
        """<p>Restores a previous policy version as a new, immutable version of a core network policy. A subsequent change set is created showing the differences between the LIVE policy and restored policy.</p>

        Args:
            core_network_id (str): <p>The ID of a core network.</p>
            policy_version_id (int): <p>The ID of the policy version to restore.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.restore_core_network_policy_version_request.RestoreCoreNetworkPolicyVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.restore_core_network_policy_version_response.RestoreCoreNetworkPolicyVersionResponse"
        ]:
            import capo_networkmanager._operations.network_manager.restore_core_network_policy_version

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.restore_core_network_policy_version.async_restore_core_network_policy_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RestoreCoreNetworkPolicyVersion")
        )
        input_: capo_networkmanager.types.restore_core_network_policy_version_request.RestoreCoreNetworkPolicyVersionRequest = {
            "core_network_id": core_network_id,
            "policy_version_id": policy_version_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_core_network_policy_dry_run(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        policy_version_id: "capo_networkmanager.types.integer.Integer",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.start_core_network_policy_dry_run_response.StartCoreNetworkPolicyDryRunResponse":
        """<p>Starts a dry run of a core network policy version. A dry run calculates the routes that the policy version produces, without applying the policy version to your core network. Use <code>ListCoreNetworkDryRunRoutes</code> to compare these routes to the current routes of your core network.</p> <p>The dry run is in the <code>PENDING</code> state when it starts, and changes to <code>AVAILABLE</code> when its results are ready. To check the state of a dry run, call <code>GetCoreNetworkPolicy</code> and check the <code>DryRunState</code> of the policy version.</p>

        Args:
            core_network_id (str): <p>The ID of the core network.</p>
            policy_version_id (int): <p>The ID of the policy version for which to start the dry run.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If a dry run is already in the <code>PENDING</code> state for the policy version, the service returns the current <code>DryRunState</code> of that dry run and doesn't start another dry run.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Starting a dry run of a core network policy version

            >>> await client.start_core_network_policy_dry_run(core_network_id='core-network-0123456789abcdef0', policy_version_id=2, client_token='a1b2c3d4-5678-90ab-cdef-EXAMPLE11111')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.start_core_network_policy_dry_run_request.StartCoreNetworkPolicyDryRunRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.start_core_network_policy_dry_run_response.StartCoreNetworkPolicyDryRunResponse"
        ]:
            import capo_networkmanager._operations.network_manager.start_core_network_policy_dry_run

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.start_core_network_policy_dry_run.async_start_core_network_policy_dry_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartCoreNetworkPolicyDryRun")
        )
        input_: capo_networkmanager.types.start_core_network_policy_dry_run_request.StartCoreNetworkPolicyDryRunRequest = {
            "core_network_id": core_network_id,
            "policy_version_id": policy_version_id,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_organization_service_access_update(
        self,
        *,
        action: "capo_networkmanager.types.action.Action",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.start_organization_service_access_update_response.StartOrganizationServiceAccessUpdateResponse":
        """<p>Enables the Network Manager service for an Amazon Web Services Organization. This can only be called by a management account within the organization. </p>

        Args:
            action (str): <p>The action to take for the update request. This can be either <code>ENABLE</code> or <code>DISABLE</code>.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.start_organization_service_access_update_request.StartOrganizationServiceAccessUpdateRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.start_organization_service_access_update_response.StartOrganizationServiceAccessUpdateResponse"
        ]:
            import capo_networkmanager._operations.network_manager.start_organization_service_access_update

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.start_organization_service_access_update.async_start_organization_service_access_update(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartOrganizationServiceAccessUpdate")
        )
        input_: capo_networkmanager.types.start_organization_service_access_update_request.StartOrganizationServiceAccessUpdateRequest = {
            "action": action
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_route_analysis(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        source: "capo_networkmanager.types.route_analysis_endpoint_options_specification.RouteAnalysisEndpointOptionsSpecification",
        destination: "capo_networkmanager.types.route_analysis_endpoint_options_specification.RouteAnalysisEndpointOptionsSpecification",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        include_return_path: Optional[
            "capo_networkmanager.types.boolean.Boolean"
        ] = None,
        use_middleboxes: Optional["capo_networkmanager.types.boolean.Boolean"] = None,
    ) -> "capo_networkmanager.types.start_route_analysis_response.StartRouteAnalysisResponse":
        """<p>Starts analyzing the routing path between the specified source and destination. For more information, see <a href="https://docs.aws.amazon.com/vpc/latest/tgw/route-analyzer.html">Route Analyzer</a>.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            source (capo_networkmanager.types.route_analysis_endpoint_options_specification.RouteAnalysisEndpointOptionsSpecification): <p>The source from which traffic originates.</p>
            destination (capo_networkmanager.types.route_analysis_endpoint_options_specification.RouteAnalysisEndpointOptionsSpecification): <p>The destination.</p>
            include_return_path (bool, optional): <p>Indicates whether to analyze the return path. The default is <code>false</code>.</p>
            use_middleboxes (bool, optional): <p>Indicates whether to include the location of middlebox appliances in the route analysis. The default is <code>false</code>.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.start_route_analysis_request.StartRouteAnalysisRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.start_route_analysis_response.StartRouteAnalysisResponse"
        ]:
            import capo_networkmanager._operations.network_manager.start_route_analysis

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.start_route_analysis.async_start_route_analysis(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartRouteAnalysis")
        )
        input_: capo_networkmanager.types.start_route_analysis_request.StartRouteAnalysisRequest = {
            "global_network_id": global_network_id,
            "source": source,
            "destination": destination,
        }
        if include_return_path is not None:
            input_["include_return_path"] = include_return_path
        if use_middleboxes is not None:
            input_["use_middleboxes"] = use_middleboxes

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def tag_resource(
        self,
        *,
        resource_arn: "capo_networkmanager.types.resource_arn.ResourceArn",
        tags: "capo_networkmanager.types.tag_list.TagList",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.tag_resource_response.TagResourceResponse":
        """<p>Tags a specified resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>
            tags (list[capo_networkmanager.types.tag.Tag]): <p>The tags to apply to the specified resource.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_networkmanager._operations.network_manager.tag_resource

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_networkmanager.types.tag_resource_request.TagResourceRequest = {
            "resource_arn": resource_arn,
            "tags": tags,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def untag_resource(
        self,
        *,
        resource_arn: "capo_networkmanager.types.resource_arn.ResourceArn",
        tag_keys: "capo_networkmanager.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes tags from a specified resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>
            tag_keys (list[str]): <p>The tag keys to remove from the specified resource.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_networkmanager._operations.network_manager.untag_resource

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_networkmanager.types.untag_resource_request.UntagResourceRequest = {
            "resource_arn": resource_arn,
            "tag_keys": tag_keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_attachment_nat_configuration(
        self,
        *,
        attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        nat_gateway_support: Optional[
            "capo_networkmanager.types.nat_gateway_support_value.NatGatewaySupportValue"
        ] = None,
        nat_system_route_support: Optional[
            "capo_networkmanager.types.boxed_boolean.BoxedBoolean"
        ] = None,
        nat_gateway_rules: Optional[
            "capo_networkmanager.types.nat_rule_request_list.NatRuleRequestList"
        ] = None,
        client_token: Optional[
            "capo_networkmanager.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_networkmanager.types.update_attachment_nat_configuration_response.UpdateAttachmentNatConfigurationResponse":
        """<p>Updates the NAT configuration of a core network attachment. You can enable or disable NAT gateway support, specify whether the core network installs system routes for the NAT CIDR blocks, and replace the NAT rules of the attachment. Specify at least one of <code>NatGatewaySupport</code>, <code>NatSystemRouteSupport</code>, or <code>NatGatewayRules</code>.</p> <p>Only the core network owner can update the NAT configuration of an attachment. The attachment must be in the <code>AVAILABLE</code>, <code>PENDING_ATTACHMENT_ACCEPTANCE</code>, or <code>PENDING_TAG_ACCEPTANCE</code> state. Changes are applied asynchronously, and the attachment is in the <code>UPDATING</code> state while they are applied. If the attachment is pending acceptance, the NAT configuration is stored and is applied after the attachment is accepted.</p>

        Args:
            attachment_id (str): <p>The ID of the attachment to update the NAT configuration for.</p>
            nat_gateway_support (capo_networkmanager.types.nat_gateway_support_value.NatGatewaySupportValue, optional): <p>Specifies whether to enable or disable NAT gateway support on the attachment. When you disable NAT gateway support, the attachment keeps its NAT rules but doesn't apply them. To enable NAT gateway support, the attachment must have at least one NAT rule, either specified in this request or already configured on the attachment. If you omit this parameter, NAT gateway support is unchanged.</p>
            nat_system_route_support (bool, optional): <p>Specifies whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules. System routes have a route type of <code>SYSTEM</code>. NAT is applied to traffic whether or not this option is enabled. If you omit this parameter, the current value is unchanged.</p>
            nat_gateway_rules (list[capo_networkmanager.types.nat_rule_request.NatRuleRequest], optional): <p>The complete set of NAT rules for the attachment, up to 50 rules. The rules that you specify replace the existing rules of the attachment, matched by rule number. Existing rules that aren't included in the request are deleted. To delete all NAT rules, specify an empty list. You can delete all NAT rules only when NAT gateway support is disabled, or when you disable it in the same request. If you omit this parameter, the existing rules are unchanged.</p>
            client_token (str, optional): <p>The client token associated with the request.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.update_attachment_nat_configuration_request.UpdateAttachmentNatConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.update_attachment_nat_configuration_response.UpdateAttachmentNatConfigurationResponse"
        ]:
            import capo_networkmanager._operations.network_manager.update_attachment_nat_configuration

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.update_attachment_nat_configuration.async_update_attachment_nat_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAttachmentNatConfiguration")
        )
        input_: capo_networkmanager.types.update_attachment_nat_configuration_request.UpdateAttachmentNatConfigurationRequest = {
            "attachment_id": attachment_id
        }
        if nat_gateway_support is not None:
            input_["nat_gateway_support"] = nat_gateway_support
        if nat_system_route_support is not None:
            input_["nat_system_route_support"] = nat_system_route_support
        if nat_gateway_rules is not None:
            input_["nat_gateway_rules"] = nat_gateway_rules
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_connection(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        connection_id: "capo_networkmanager.types.connection_id.ConnectionId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        link_id: Optional["capo_networkmanager.types.link_id.LinkId"] = None,
        connected_link_id: Optional["capo_networkmanager.types.link_id.LinkId"] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
    ) -> (
        "capo_networkmanager.types.update_connection_response.UpdateConnectionResponse"
    ):
        """<p>Updates the information for an existing connection. To remove information for any of the parameters, specify an empty string.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            connection_id (str): <p>The ID of the connection.</p>
            link_id (str, optional): <p>The ID of the link for the first device in the connection.</p>
            connected_link_id (str, optional): <p>The ID of the link for the second device in the connection.</p>
            description (str, optional): <p>A description of the connection.</p> <p>Length Constraints: Maximum length of 256 characters.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.update_connection_request.UpdateConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.update_connection_response.UpdateConnectionResponse"
        ]:
            import capo_networkmanager._operations.network_manager.update_connection

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.update_connection.async_update_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateConnection")
        )
        input_: capo_networkmanager.types.update_connection_request.UpdateConnectionRequest = {
            "global_network_id": global_network_id,
            "connection_id": connection_id,
        }
        if link_id is not None:
            input_["link_id"] = link_id
        if connected_link_id is not None:
            input_["connected_link_id"] = connected_link_id
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_context_store(
        self,
        *,
        context_store_id: "capo_networkmanager.types.context_store_id.ContextStoreId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
    ) -> "capo_networkmanager.types.update_context_store_response.UpdateContextStoreResponse":
        """<p>Updates the description of a context store. The context store must be in the <code>AVAILABLE</code> state.</p>

        Args:
            context_store_id (str): <p>The ID of the context store.</p>
            description (str, optional): <p>The new description of the context store.</p> <p>Constraints: Maximum length of 256 characters. Only printable ASCII characters are allowed.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.update_context_store_request.UpdateContextStoreRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.update_context_store_response.UpdateContextStoreResponse"
        ]:
            import capo_networkmanager._operations.network_manager.update_context_store

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.update_context_store.async_update_context_store(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateContextStore")
        )
        input_: capo_networkmanager.types.update_context_store_request.UpdateContextStoreRequest = {
            "context_store_id": context_store_id
        }
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_core_network(
        self,
        *,
        core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
    ) -> "capo_networkmanager.types.update_core_network_response.UpdateCoreNetworkResponse":
        """<p>Updates the description of a core network.</p>

        Args:
            core_network_id (str): <p>The ID of a core network.</p>
            description (str, optional): <p>The description of the update.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.update_core_network_request.UpdateCoreNetworkRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.update_core_network_response.UpdateCoreNetworkResponse"
        ]:
            import capo_networkmanager._operations.network_manager.update_core_network

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.update_core_network.async_update_core_network(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateCoreNetwork")
        )
        input_: capo_networkmanager.types.update_core_network_request.UpdateCoreNetworkRequest = {
            "core_network_id": core_network_id
        }
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_device(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        device_id: "capo_networkmanager.types.device_id.DeviceId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        aws_location: Optional[
            "capo_networkmanager.types.aws_location.AWSLocation"
        ] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        type: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        vendor: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        model: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        serial_number: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        location: Optional["capo_networkmanager.types.location.Location"] = None,
        site_id: Optional["capo_networkmanager.types.site_id.SiteId"] = None,
    ) -> "capo_networkmanager.types.update_device_response.UpdateDeviceResponse":
        """<p>Updates the details for an existing device. To remove information for any of the parameters, specify an empty string.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            device_id (str): <p>The ID of the device.</p>
            aws_location (capo_networkmanager.types.aws_location.AWSLocation, optional): <p>The Amazon Web Services location of the device, if applicable. For an on-premises device, you can omit this parameter.</p>
            description (str, optional): <p>A description of the device.</p> <p>Constraints: Maximum length of 256 characters.</p>
            type (str, optional): <p>The type of the device.</p>
            vendor (str, optional): <p>The vendor of the device.</p> <p>Constraints: Maximum length of 128 characters.</p>
            model (str, optional): <p>The model of the device.</p> <p>Constraints: Maximum length of 128 characters.</p>
            serial_number (str, optional): <p>The serial number of the device.</p> <p>Constraints: Maximum length of 128 characters.</p>
            site_id (str, optional): <p>The ID of the site.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.update_device_request.UpdateDeviceRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.update_device_response.UpdateDeviceResponse"
        ]:
            import capo_networkmanager._operations.network_manager.update_device

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.update_device.async_update_device(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_networkmanager.types.update_device_request.UpdateDeviceRequest",
        ) -> dict[str, Any]:
            import capo_networkmanager.types.update_device_request

            return capo_networkmanager.types.update_device_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_networkmanager.types.update_device_response.UpdateDeviceResponse",
        ) -> dict[str, Any]:
            import capo_networkmanager.types.update_device_response

            return capo_networkmanager.types.update_device_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateDevice", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_networkmanager.types.update_device_request.UpdateDeviceRequest = {
            "global_network_id": global_network_id,
            "device_id": device_id,
        }
        if aws_location is not None:
            input_["aws_location"] = aws_location
        if description is not None:
            input_["description"] = description
        if type is not None:
            input_["type"] = type
        if vendor is not None:
            input_["vendor"] = vendor
        if model is not None:
            input_["model"] = model
        if serial_number is not None:
            input_["serial_number"] = serial_number
        if location is not None:
            input_["location"] = location
        if site_id is not None:
            input_["site_id"] = site_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_direct_connect_gateway_attachment(
        self,
        *,
        attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        edge_locations: Optional[
            "capo_networkmanager.types.external_region_code_list.ExternalRegionCodeList"
        ] = None,
    ) -> "capo_networkmanager.types.update_direct_connect_gateway_attachment_response.UpdateDirectConnectGatewayAttachmentResponse":
        """<p>Updates the edge locations associated with an Amazon Web Services Direct Connect gateway attachment. </p>

        Args:
            attachment_id (str): <p>The ID of the Direct Connect gateway attachment for the updated edge locations. </p>
            edge_locations (list[str], optional): <p>One or more edge locations to update for the Direct Connect gateway attachment. The updated array of edge locations overwrites the previous array of locations. <code>EdgeLocations</code> is only used for Direct Connect gateway attachments.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.update_direct_connect_gateway_attachment_request.UpdateDirectConnectGatewayAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.update_direct_connect_gateway_attachment_response.UpdateDirectConnectGatewayAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.update_direct_connect_gateway_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.update_direct_connect_gateway_attachment.async_update_direct_connect_gateway_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateDirectConnectGatewayAttachment")
        )
        input_: capo_networkmanager.types.update_direct_connect_gateway_attachment_request.UpdateDirectConnectGatewayAttachmentRequest = {
            "attachment_id": attachment_id
        }
        if edge_locations is not None:
            input_["edge_locations"] = edge_locations

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_global_network(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
    ) -> "capo_networkmanager.types.update_global_network_response.UpdateGlobalNetworkResponse":
        """<p>Updates an existing global network. To remove information for any of the parameters, specify an empty string.</p>

        Args:
            global_network_id (str): <p>The ID of your global network.</p>
            description (str, optional): <p>A description of the global network.</p> <p>Constraints: Maximum length of 256 characters.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.update_global_network_request.UpdateGlobalNetworkRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.update_global_network_response.UpdateGlobalNetworkResponse"
        ]:
            import capo_networkmanager._operations.network_manager.update_global_network

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.update_global_network.async_update_global_network(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateGlobalNetwork")
        )
        input_: capo_networkmanager.types.update_global_network_request.UpdateGlobalNetworkRequest = {
            "global_network_id": global_network_id
        }
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_link(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        link_id: "capo_networkmanager.types.link_id.LinkId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        type: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        bandwidth: Optional["capo_networkmanager.types.bandwidth.Bandwidth"] = None,
        provider: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
    ) -> "capo_networkmanager.types.update_link_response.UpdateLinkResponse":
        """<p>Updates the details for an existing link. To remove information for any of the parameters, specify an empty string.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            link_id (str): <p>The ID of the link.</p>
            description (str, optional): <p>A description of the link.</p> <p>Constraints: Maximum length of 256 characters.</p>
            type (str, optional): <p>The type of the link.</p> <p>Constraints: Maximum length of 128 characters.</p>
            bandwidth (capo_networkmanager.types.bandwidth.Bandwidth, optional): <p>The upload and download speed in Mbps. </p>
            provider (str, optional): <p>The provider of the link.</p> <p>Constraints: Maximum length of 128 characters.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service limit was exceeded.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.update_link_request.UpdateLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.update_link_response.UpdateLinkResponse"
        ]:
            import capo_networkmanager._operations.network_manager.update_link

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.update_link.async_update_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateLink")
        )
        input_: capo_networkmanager.types.update_link_request.UpdateLinkRequest = {
            "global_network_id": global_network_id,
            "link_id": link_id,
        }
        if description is not None:
            input_["description"] = description
        if type is not None:
            input_["type"] = type
        if bandwidth is not None:
            input_["bandwidth"] = bandwidth
        if provider is not None:
            input_["provider"] = provider

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_network_resource_metadata(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        resource_arn: "capo_networkmanager.types.resource_arn.ResourceArn",
        metadata: "capo_networkmanager.types.network_resource_metadata_map.NetworkResourceMetadataMap",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
    ) -> "capo_networkmanager.types.update_network_resource_metadata_response.UpdateNetworkResourceMetadataResponse":
        """<p>Updates the resource metadata for the specified global network.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            resource_arn (str): <p>The ARN of the resource.</p>
            metadata (dict[str, str]): <p>The resource metadata.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.update_network_resource_metadata_request.UpdateNetworkResourceMetadataRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.update_network_resource_metadata_response.UpdateNetworkResourceMetadataResponse"
        ]:
            import capo_networkmanager._operations.network_manager.update_network_resource_metadata

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.update_network_resource_metadata.async_update_network_resource_metadata(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateNetworkResourceMetadata")
        )
        input_: capo_networkmanager.types.update_network_resource_metadata_request.UpdateNetworkResourceMetadataRequest = {
            "global_network_id": global_network_id,
            "resource_arn": resource_arn,
            "metadata": metadata,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_network_scope(
        self,
        *,
        network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        name: Optional["capo_networkmanager.types.resource_name.ResourceName"] = None,
        network_scope_regions: Optional[
            "capo_networkmanager.types.network_scope_region_list.NetworkScopeRegionList"
        ] = None,
    ) -> "capo_networkmanager.types.update_network_scope_response.UpdateNetworkScopeResponse":
        """<p>Updates the name or the Regions of a network scope. You must specify at least one of <code>Name</code> or <code>NetworkScopeRegions</code>. The network scope must be in the <code>AVAILABLE</code> state. You can't change the access mode of a network scope.</p> <p>A change to the Regions takes effect asynchronously, and the network scope is in the <code>UPDATING</code> state until the change is complete. A change to the name only takes effect immediately.</p>

        Args:
            network_scope_id (str): <p>The ID of the network scope to update.</p>
            name (str, optional): <p>The new name of the network scope. The name can be up to 128 characters long and can contain letters, numbers, and spaces, as well as the following characters: . _ : / + = @ -. If you omit this parameter, the name is unchanged.</p>
            network_scope_regions (list[str], optional): <p>The complete set of AWS Regions for the network scope. The Regions that you specify replace the existing Regions of the network scope. Each Region must be one where AWS Ops Agent for networking is available. If you omit this parameter, the Regions are unchanged.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Adding a Region to a network scope

            >>> await client.update_network_scope(network_scope_id='network-scope-0123456789abcdef0', network_scope_regions=['us-east-1', 'us-west-2', 'eu-west-1'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.update_network_scope_request.UpdateNetworkScopeRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.update_network_scope_response.UpdateNetworkScopeResponse"
        ]:
            import capo_networkmanager._operations.network_manager.update_network_scope

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.update_network_scope.async_update_network_scope(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateNetworkScope")
        )
        input_: capo_networkmanager.types.update_network_scope_request.UpdateNetworkScopeRequest = {
            "network_scope_id": network_scope_id
        }
        if name is not None:
            input_["name"] = name
        if network_scope_regions is not None:
            input_["network_scope_regions"] = network_scope_regions

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_site(
        self,
        *,
        global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId",
        site_id: "capo_networkmanager.types.site_id.SiteId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        location: Optional["capo_networkmanager.types.location.Location"] = None,
    ) -> "capo_networkmanager.types.update_site_response.UpdateSiteResponse":
        """<p>Updates the information for an existing site. To remove information for any of the parameters, specify an empty string.</p>

        Args:
            global_network_id (str): <p>The ID of the global network.</p>
            site_id (str): <p>The ID of your site.</p>
            description (str, optional): <p>A description of your site.</p> <p>Constraints: Maximum length of 256 characters.</p>
            location (capo_networkmanager.types.location.Location, optional): <p>The site location:</p> <ul> <li> <p> <code>Address</code>: The physical address of the site.</p> </li> <li> <p> <code>Latitude</code>: The latitude of the site. </p> </li> <li> <p> <code>Longitude</code>: The longitude of the site.</p> </li> </ul>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.update_site_request.UpdateSiteRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.update_site_response.UpdateSiteResponse"
        ]:
            import capo_networkmanager._operations.network_manager.update_site

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.update_site.async_update_site(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_networkmanager.types.update_site_request.UpdateSiteRequest",
        ) -> dict[str, Any]:
            import capo_networkmanager.types.update_site_request

            return capo_networkmanager.types.update_site_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_networkmanager.types.update_site_response.UpdateSiteResponse",
        ) -> dict[str, Any]:
            import capo_networkmanager.types.update_site_response

            return capo_networkmanager.types.update_site_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateSite", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_networkmanager.types.update_site_request.UpdateSiteRequest = {
            "global_network_id": global_network_id,
            "site_id": site_id,
        }
        if description is not None:
            input_["description"] = description
        if location is not None:
            input_["location"] = location

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_sse_connect(
        self,
        *,
        sse_connect_id: "capo_networkmanager.types.sse_connect_id.SseConnectId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        sse_regions: Optional[
            "capo_networkmanager.types.sse_region_name_list.SseRegionNameList"
        ] = None,
        description: Optional[
            "capo_networkmanager.types.constrained_string.ConstrainedString"
        ] = None,
        dry_run: Optional["capo_networkmanager.types.boolean.Boolean"] = None,
    ) -> (
        "capo_networkmanager.types.update_sse_connect_response.UpdateSseConnectResponse"
    ):
        """<p>Updates the description or the Regions of an SSE connect. Specify at least one of <code>Description</code> or <code>SseRegions</code>. You can't change the SSE provider. The SSE connect must be in the <code>AVAILABLE</code> state.</p> <p>You can't remove a Region while a core network is attached to the SSE connect in that Region. Update the core network attachment first.</p>

        Args:
            sse_connect_id (str): <p>The ID of the SSE connect to update.</p>
            sse_regions (list[str], optional): <p>The complete list of Regions where the SSE connect peers with the SSE provider. This list replaces the current Regions. You must specify at least two Regions, and the SSE provider must be available in each Region. If you omit this parameter, the Regions are unchanged.</p>
            description (str, optional): <p>The new description of the SSE connect. If you omit this parameter, the description is unchanged.</p>
            dry_run (bool, optional): <p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>AccessDeniedException</code>.</p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.dry_run_operation.DryRunOperation: <p>You have the required permissions. You specified the <code>DryRun</code> parameter, so the request didn't run.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To update the Regions of an SSE connect
            The following example replaces the Regions of an SSE connect with aa-example-1, aa-example-2, and aa-example-3.

            >>> await client.update_sse_connect(sse_connect_id='sse-connect-1234567890abcdef0', sse_regions=['aa-example-1', 'aa-example-2', 'aa-example-3'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.update_sse_connect_request.UpdateSseConnectRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.update_sse_connect_response.UpdateSseConnectResponse"
        ]:
            import capo_networkmanager._operations.network_manager.update_sse_connect

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.update_sse_connect.async_update_sse_connect(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateSseConnect")
        )
        input_: capo_networkmanager.types.update_sse_connect_request.UpdateSseConnectRequest = {
            "sse_connect_id": sse_connect_id
        }
        if sse_regions is not None:
            input_["sse_regions"] = sse_regions
        if description is not None:
            input_["description"] = description
        if dry_run is not None:
            input_["dry_run"] = dry_run

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_vpc_attachment(
        self,
        *,
        attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId",
        config_overrides: Optional[AsyncNetworkManagerClientConfig] = None,
        add_subnet_arns: Optional[
            "capo_networkmanager.types.subnet_arn_list.SubnetArnList"
        ] = None,
        remove_subnet_arns: Optional[
            "capo_networkmanager.types.subnet_arn_list.SubnetArnList"
        ] = None,
        options: Optional["capo_networkmanager.types.vpc_options.VpcOptions"] = None,
    ) -> "capo_networkmanager.types.update_vpc_attachment_response.UpdateVpcAttachmentResponse":
        """<p>Updates a VPC attachment.</p>

        Args:
            attachment_id (str): <p>The ID of the attachment.</p>
            add_subnet_arns (list[str], optional): <p>Adds a subnet ARN to the VPC attachment.</p>
            remove_subnet_arns (list[str], optional): <p>Removes a subnet ARN from the attachment.</p>
            options (capo_networkmanager.types.vpc_options.VpcOptions, optional): <p>Additional options for updating the VPC attachment. </p>

        Raises:
            capo_networkmanager.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_networkmanager.errors.conflict_exception.ConflictException: <p>There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.</p>
            capo_networkmanager.errors.internal_server_exception.InternalServerException: <p>The request has failed due to an internal error.</p>
            capo_networkmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found.</p>
            capo_networkmanager.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_networkmanager.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints.</p>
            capo_networkmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_networkmanager.types.update_vpc_attachment_request.UpdateVpcAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_networkmanager.types.update_vpc_attachment_response.UpdateVpcAttachmentResponse"
        ]:
            import capo_networkmanager._operations.network_manager.update_vpc_attachment

            (
                output,
                http_response,
            ) = await capo_networkmanager._operations.network_manager.update_vpc_attachment.async_update_vpc_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateVpcAttachment")
        )
        input_: capo_networkmanager.types.update_vpc_attachment_request.UpdateVpcAttachmentRequest = {
            "attachment_id": attachment_id
        }
        if add_subnet_arns is not None:
            input_["add_subnet_arns"] = add_subnet_arns
        if remove_subnet_arns is not None:
            input_["remove_subnet_arns"] = remove_subnet_arns
        if options is not None:
            input_["options"] = options

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
