"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspacesService``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_workspaces._auth._signers
import capo_workspaces._auth._sigv4
from capo_workspaces._auth._identity import Credentials
from capo_workspaces._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_workspaces._auth._zapros_handler import AuthMiddleware
from capo_workspaces._pagination import resolve_path as _resolve_path
from capo_workspaces._services._aws_config import aaws_config
from capo_workspaces._services._pipeline import (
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
    import capo_workspaces.types.accept_account_link_invitation_request
    import capo_workspaces.types.accept_account_link_invitation_result
    import capo_workspaces.types.account_link
    import capo_workspaces.types.account_model
    import capo_workspaces.types.account_model_id_list
    import capo_workspaces.types.active_directory_config
    import capo_workspaces.types.add_in_name
    import capo_workspaces.types.add_in_url
    import capo_workspaces.types.agent_enforced_policy_id
    import capo_workspaces.types.agent_enforced_policy_list_summary
    import capo_workspaces.types.agent_enforced_policy_lookup_id_list
    import capo_workspaces.types.agent_runtime_lookup_id_list
    import capo_workspaces.types.agentic_connector_activation_status
    import capo_workspaces.types.agentic_connector_id
    import capo_workspaces.types.agentic_connector_id_list
    import capo_workspaces.types.agentic_connector_lookup_id_list
    import capo_workspaces.types.agentic_connector_summary
    import capo_workspaces.types.agentic_connector_target_activation_status
    import capo_workspaces.types.agentic_context_body
    import capo_workspaces.types.agentic_context_description
    import capo_workspaces.types.agentic_context_id
    import capo_workspaces.types.agentic_context_id_list
    import capo_workspaces.types.agentic_context_lookup_id_list
    import capo_workspaces.types.agentic_context_name
    import capo_workspaces.types.agentic_context_summary
    import capo_workspaces.types.agentic_context_target_file_path
    import capo_workspaces.types.agentic_context_type
    import capo_workspaces.types.agentic_management_mode
    import capo_workspaces.types.agentic_model_id_list
    import capo_workspaces.types.agentic_persona_configuration_description
    import capo_workspaces.types.agentic_persona_configuration_id
    import capo_workspaces.types.agentic_persona_configuration_lookup_id_list
    import capo_workspaces.types.agentic_persona_configuration_name
    import capo_workspaces.types.agentic_persona_configuration_summary
    import capo_workspaces.types.amazon_uuid
    import capo_workspaces.types.application_associated_resource_type_list
    import capo_workspaces.types.application_list
    import capo_workspaces.types.application_settings_request
    import capo_workspaces.types.arn
    import capo_workspaces.types.associate_account_models_request
    import capo_workspaces.types.associate_account_models_result
    import capo_workspaces.types.associate_agent_enforced_policy_request
    import capo_workspaces.types.associate_agent_enforced_policy_result
    import capo_workspaces.types.associate_connection_alias_request
    import capo_workspaces.types.associate_connection_alias_result
    import capo_workspaces.types.associate_ip_groups_request
    import capo_workspaces.types.associate_ip_groups_result
    import capo_workspaces.types.associate_workspace_agentic_connectors_request
    import capo_workspaces.types.associate_workspace_agentic_connectors_result
    import capo_workspaces.types.associate_workspace_agentic_contexts_request
    import capo_workspaces.types.associate_workspace_agentic_contexts_result
    import capo_workspaces.types.associate_workspace_application_request
    import capo_workspaces.types.associate_workspace_application_result
    import capo_workspaces.types.associate_workspace_enforced_policy_request
    import capo_workspaces.types.associate_workspace_enforced_policy_result
    import capo_workspaces.types.associate_workspace_models_request
    import capo_workspaces.types.associate_workspace_models_result
    import capo_workspaces.types.authorize_ip_rules_request
    import capo_workspaces.types.authorize_ip_rules_result
    import capo_workspaces.types.aws_account
    import capo_workspaces.types.batch_get_agent_enforced_policy_request
    import capo_workspaces.types.batch_get_agent_enforced_policy_result
    import capo_workspaces.types.batch_get_agent_runtime_request
    import capo_workspaces.types.batch_get_agent_runtime_result
    import capo_workspaces.types.batch_get_agentic_connector_request
    import capo_workspaces.types.batch_get_agentic_connector_result
    import capo_workspaces.types.batch_get_agentic_context_metadata_request
    import capo_workspaces.types.batch_get_agentic_context_metadata_result
    import capo_workspaces.types.batch_get_agentic_persona_configuration_request
    import capo_workspaces.types.batch_get_agentic_persona_configuration_result
    import capo_workspaces.types.batch_get_model_request
    import capo_workspaces.types.batch_get_model_result
    import capo_workspaces.types.batch_get_workspace_enforced_policy_request
    import capo_workspaces.types.batch_get_workspace_enforced_policy_result
    import capo_workspaces.types.boolean_object
    import capo_workspaces.types.bundle_associated_resource_type_list
    import capo_workspaces.types.bundle_id
    import capo_workspaces.types.bundle_id_list
    import capo_workspaces.types.bundle_owner
    import capo_workspaces.types.capacity
    import capo_workspaces.types.certificate_based_auth_properties
    import capo_workspaces.types.client_device_type_list
    import capo_workspaces.types.client_properties
    import capo_workspaces.types.client_token
    import capo_workspaces.types.compute_list
    import capo_workspaces.types.compute_type
    import capo_workspaces.types.connection_alias_id
    import capo_workspaces.types.connection_alias_id_list
    import capo_workspaces.types.connection_alias_permission
    import capo_workspaces.types.connection_string
    import capo_workspaces.types.copy_workspace_image_request
    import capo_workspaces.types.copy_workspace_image_result
    import capo_workspaces.types.create_account_link_invitation_request
    import capo_workspaces.types.create_account_link_invitation_result
    import capo_workspaces.types.create_agent_enforced_policy_request
    import capo_workspaces.types.create_agent_enforced_policy_result
    import capo_workspaces.types.create_agentic_context_request
    import capo_workspaces.types.create_agentic_context_result
    import capo_workspaces.types.create_agentic_persona_configuration_request
    import capo_workspaces.types.create_agentic_persona_configuration_result
    import capo_workspaces.types.create_connect_client_add_in_request
    import capo_workspaces.types.create_connect_client_add_in_result
    import capo_workspaces.types.create_connection_alias_request
    import capo_workspaces.types.create_connection_alias_result
    import capo_workspaces.types.create_ip_group_request
    import capo_workspaces.types.create_ip_group_result
    import capo_workspaces.types.create_standby_workspaces_request
    import capo_workspaces.types.create_standby_workspaces_result
    import capo_workspaces.types.create_tags_request
    import capo_workspaces.types.create_tags_result
    import capo_workspaces.types.create_updated_workspace_image_request
    import capo_workspaces.types.create_updated_workspace_image_result
    import capo_workspaces.types.create_workspace_bundle_request
    import capo_workspaces.types.create_workspace_bundle_result
    import capo_workspaces.types.create_workspace_enforced_policy_request
    import capo_workspaces.types.create_workspace_enforced_policy_result
    import capo_workspaces.types.create_workspace_image_request
    import capo_workspaces.types.create_workspace_image_result
    import capo_workspaces.types.create_workspaces_pool_request
    import capo_workspaces.types.create_workspaces_pool_result
    import capo_workspaces.types.create_workspaces_request
    import capo_workspaces.types.create_workspaces_result
    import capo_workspaces.types.custom_image_protocol
    import capo_workspaces.types.data_replication
    import capo_workspaces.types.dedicated_tenancy_management_cidr_range
    import capo_workspaces.types.dedicated_tenancy_support_enum
    import capo_workspaces.types.default_import_client_branding_attributes
    import capo_workspaces.types.deletable_certificate_based_auth_properties_list
    import capo_workspaces.types.deletable_iam_properties_list
    import capo_workspaces.types.deletable_saml_properties_list
    import capo_workspaces.types.delete_account_link_invitation_request
    import capo_workspaces.types.delete_account_link_invitation_result
    import capo_workspaces.types.delete_agent_enforced_policy_request
    import capo_workspaces.types.delete_agent_enforced_policy_result
    import capo_workspaces.types.delete_agentic_context_request
    import capo_workspaces.types.delete_agentic_context_result
    import capo_workspaces.types.delete_agentic_persona_configuration_request
    import capo_workspaces.types.delete_agentic_persona_configuration_result
    import capo_workspaces.types.delete_client_branding_request
    import capo_workspaces.types.delete_client_branding_result
    import capo_workspaces.types.delete_connect_client_add_in_request
    import capo_workspaces.types.delete_connect_client_add_in_result
    import capo_workspaces.types.delete_connection_alias_request
    import capo_workspaces.types.delete_connection_alias_result
    import capo_workspaces.types.delete_ip_group_request
    import capo_workspaces.types.delete_ip_group_result
    import capo_workspaces.types.delete_tags_request
    import capo_workspaces.types.delete_tags_result
    import capo_workspaces.types.delete_workspace_bundle_request
    import capo_workspaces.types.delete_workspace_bundle_result
    import capo_workspaces.types.delete_workspace_enforced_policy_request
    import capo_workspaces.types.delete_workspace_enforced_policy_result
    import capo_workspaces.types.delete_workspace_image_request
    import capo_workspaces.types.delete_workspace_image_result
    import capo_workspaces.types.deploy_workspace_applications_request
    import capo_workspaces.types.deploy_workspace_applications_result
    import capo_workspaces.types.deregister_workspace_directory_request
    import capo_workspaces.types.deregister_workspace_directory_result
    import capo_workspaces.types.describe_account_modifications_request
    import capo_workspaces.types.describe_account_modifications_result
    import capo_workspaces.types.describe_account_request
    import capo_workspaces.types.describe_account_result
    import capo_workspaces.types.describe_application_associations_request
    import capo_workspaces.types.describe_application_associations_result
    import capo_workspaces.types.describe_applications_request
    import capo_workspaces.types.describe_applications_result
    import capo_workspaces.types.describe_bundle_associations_request
    import capo_workspaces.types.describe_bundle_associations_result
    import capo_workspaces.types.describe_client_branding_request
    import capo_workspaces.types.describe_client_branding_result
    import capo_workspaces.types.describe_client_properties_request
    import capo_workspaces.types.describe_client_properties_result
    import capo_workspaces.types.describe_connect_client_add_ins_request
    import capo_workspaces.types.describe_connect_client_add_ins_result
    import capo_workspaces.types.describe_connection_alias_permissions_request
    import capo_workspaces.types.describe_connection_alias_permissions_result
    import capo_workspaces.types.describe_connection_aliases_request
    import capo_workspaces.types.describe_connection_aliases_result
    import capo_workspaces.types.describe_custom_workspace_image_import_request
    import capo_workspaces.types.describe_custom_workspace_image_import_result
    import capo_workspaces.types.describe_image_associations_request
    import capo_workspaces.types.describe_image_associations_result
    import capo_workspaces.types.describe_ip_groups_request
    import capo_workspaces.types.describe_ip_groups_result
    import capo_workspaces.types.describe_tags_request
    import capo_workspaces.types.describe_tags_result
    import capo_workspaces.types.describe_workspace_associations_request
    import capo_workspaces.types.describe_workspace_associations_result
    import capo_workspaces.types.describe_workspace_bundles_request
    import capo_workspaces.types.describe_workspace_bundles_result
    import capo_workspaces.types.describe_workspace_directories_filter_list
    import capo_workspaces.types.describe_workspace_directories_request
    import capo_workspaces.types.describe_workspace_directories_result
    import capo_workspaces.types.describe_workspace_image_permissions_request
    import capo_workspaces.types.describe_workspace_image_permissions_result
    import capo_workspaces.types.describe_workspace_images_request
    import capo_workspaces.types.describe_workspace_images_result
    import capo_workspaces.types.describe_workspace_snapshots_request
    import capo_workspaces.types.describe_workspace_snapshots_result
    import capo_workspaces.types.describe_workspaces_connection_status_request
    import capo_workspaces.types.describe_workspaces_connection_status_result
    import capo_workspaces.types.describe_workspaces_pool_sessions_request
    import capo_workspaces.types.describe_workspaces_pool_sessions_result
    import capo_workspaces.types.describe_workspaces_pools_filters
    import capo_workspaces.types.describe_workspaces_pools_request
    import capo_workspaces.types.describe_workspaces_pools_result
    import capo_workspaces.types.describe_workspaces_request
    import capo_workspaces.types.describe_workspaces_result
    import capo_workspaces.types.directory_id
    import capo_workspaces.types.directory_id_list
    import capo_workspaces.types.disassociate_account_models_request
    import capo_workspaces.types.disassociate_account_models_result
    import capo_workspaces.types.disassociate_connection_alias_request
    import capo_workspaces.types.disassociate_connection_alias_result
    import capo_workspaces.types.disassociate_ip_groups_request
    import capo_workspaces.types.disassociate_ip_groups_result
    import capo_workspaces.types.disassociate_workspace_agentic_connectors_request
    import capo_workspaces.types.disassociate_workspace_agentic_connectors_result
    import capo_workspaces.types.disassociate_workspace_agentic_contexts_request
    import capo_workspaces.types.disassociate_workspace_agentic_contexts_result
    import capo_workspaces.types.disassociate_workspace_application_request
    import capo_workspaces.types.disassociate_workspace_application_result
    import capo_workspaces.types.disassociate_workspace_models_request
    import capo_workspaces.types.disassociate_workspace_models_result
    import capo_workspaces.types.ec2_image_id
    import capo_workspaces.types.endpoint_encryption_mode
    import capo_workspaces.types.enforced_policy_body
    import capo_workspaces.types.enforced_policy_name
    import capo_workspaces.types.get_account_link_request
    import capo_workspaces.types.get_account_link_result
    import capo_workspaces.types.get_agentic_account_setup_request
    import capo_workspaces.types.get_agentic_account_setup_result
    import capo_workspaces.types.get_agentic_context_request
    import capo_workspaces.types.get_agentic_context_result
    import capo_workspaces.types.get_agentic_workspace_configuration_request
    import capo_workspaces.types.get_agentic_workspace_configuration_result
    import capo_workspaces.types.idempotency_token
    import capo_workspaces.types.image_associated_resource_type_list
    import capo_workspaces.types.image_compute_type
    import capo_workspaces.types.image_source_identifier
    import capo_workspaces.types.image_type
    import capo_workspaces.types.image_validation_mode
    import capo_workspaces.types.import_client_branding_request
    import capo_workspaces.types.import_client_branding_result
    import capo_workspaces.types.import_custom_workspace_image_request
    import capo_workspaces.types.import_custom_workspace_image_result
    import capo_workspaces.types.import_workspace_image_request
    import capo_workspaces.types.import_workspace_image_result
    import capo_workspaces.types.infrastructure_configuration_arn
    import capo_workspaces.types.ios_import_client_branding_attributes
    import capo_workspaces.types.ip_group_desc
    import capo_workspaces.types.ip_group_id
    import capo_workspaces.types.ip_group_id_list
    import capo_workspaces.types.ip_group_name
    import capo_workspaces.types.ip_revoked_rule_list
    import capo_workspaces.types.ip_rule_list
    import capo_workspaces.types.limit
    import capo_workspaces.types.limit50
    import capo_workspaces.types.limit100
    import capo_workspaces.types.link_id
    import capo_workspaces.types.link_status_filter_list
    import capo_workspaces.types.list_account_links_request
    import capo_workspaces.types.list_account_links_result
    import capo_workspaces.types.list_account_models_request
    import capo_workspaces.types.list_account_models_result
    import capo_workspaces.types.list_agent_enforced_policies_request
    import capo_workspaces.types.list_agent_enforced_policies_result
    import capo_workspaces.types.list_agentic_connectors_request
    import capo_workspaces.types.list_agentic_connectors_result
    import capo_workspaces.types.list_agentic_contexts_request
    import capo_workspaces.types.list_agentic_contexts_result
    import capo_workspaces.types.list_agentic_persona_configurations_request
    import capo_workspaces.types.list_agentic_persona_configurations_result
    import capo_workspaces.types.list_available_management_cidr_ranges_request
    import capo_workspaces.types.list_available_management_cidr_ranges_result
    import capo_workspaces.types.list_supported_models_request
    import capo_workspaces.types.list_supported_models_result
    import capo_workspaces.types.list_workspace_enforced_policies_request
    import capo_workspaces.types.list_workspace_enforced_policies_result
    import capo_workspaces.types.management_cidr_range_constraint
    import capo_workspaces.types.management_cidr_range_max_results
    import capo_workspaces.types.microsoft_entra_config
    import capo_workspaces.types.migrate_workspace_request
    import capo_workspaces.types.migrate_workspace_result
    import capo_workspaces.types.model_lookup_id_list
    import capo_workspaces.types.model_summary
    import capo_workspaces.types.modify_account_request
    import capo_workspaces.types.modify_account_result
    import capo_workspaces.types.modify_certificate_based_auth_properties_request
    import capo_workspaces.types.modify_certificate_based_auth_properties_result
    import capo_workspaces.types.modify_client_properties_request
    import capo_workspaces.types.modify_client_properties_result
    import capo_workspaces.types.modify_endpoint_encryption_mode_request
    import capo_workspaces.types.modify_endpoint_encryption_mode_response
    import capo_workspaces.types.modify_saml_properties_request
    import capo_workspaces.types.modify_saml_properties_result
    import capo_workspaces.types.modify_selfservice_permissions_request
    import capo_workspaces.types.modify_selfservice_permissions_result
    import capo_workspaces.types.modify_streaming_properties_request
    import capo_workspaces.types.modify_streaming_properties_result
    import capo_workspaces.types.modify_workspace_access_properties_request
    import capo_workspaces.types.modify_workspace_access_properties_result
    import capo_workspaces.types.modify_workspace_creation_properties_request
    import capo_workspaces.types.modify_workspace_creation_properties_result
    import capo_workspaces.types.modify_workspace_iam_properties_request
    import capo_workspaces.types.modify_workspace_iam_properties_result
    import capo_workspaces.types.modify_workspace_properties_request
    import capo_workspaces.types.modify_workspace_properties_result
    import capo_workspaces.types.modify_workspace_state_request
    import capo_workspaces.types.modify_workspace_state_result
    import capo_workspaces.types.non_empty_string
    import capo_workspaces.types.operating_system_name_list
    import capo_workspaces.types.os_version
    import capo_workspaces.types.pagination_token
    import capo_workspaces.types.platform
    import capo_workspaces.types.pools_running_mode
    import capo_workspaces.types.reboot_workspace_requests
    import capo_workspaces.types.reboot_workspaces_request
    import capo_workspaces.types.reboot_workspaces_result
    import capo_workspaces.types.rebuild_workspace_requests
    import capo_workspaces.types.rebuild_workspaces_request
    import capo_workspaces.types.rebuild_workspaces_result
    import capo_workspaces.types.region
    import capo_workspaces.types.register_workspace_directory_request
    import capo_workspaces.types.register_workspace_directory_result
    import capo_workspaces.types.reject_account_link_invitation_request
    import capo_workspaces.types.reject_account_link_invitation_result
    import capo_workspaces.types.resource_id_list
    import capo_workspaces.types.resource_owner_type
    import capo_workspaces.types.restore_workspace_request
    import capo_workspaces.types.restore_workspace_result
    import capo_workspaces.types.revoke_ip_rules_request
    import capo_workspaces.types.revoke_ip_rules_result
    import capo_workspaces.types.root_storage
    import capo_workspaces.types.saml_properties
    import capo_workspaces.types.selfservice_permissions
    import capo_workspaces.types.standby_workspaces_list
    import capo_workspaces.types.start_agentic_account_setup_request
    import capo_workspaces.types.start_agentic_account_setup_result
    import capo_workspaces.types.start_workspace_requests
    import capo_workspaces.types.start_workspaces_pool_request
    import capo_workspaces.types.start_workspaces_pool_result
    import capo_workspaces.types.start_workspaces_request
    import capo_workspaces.types.start_workspaces_result
    import capo_workspaces.types.stop_workspace_requests
    import capo_workspaces.types.stop_workspaces_pool_request
    import capo_workspaces.types.stop_workspaces_pool_result
    import capo_workspaces.types.stop_workspaces_request
    import capo_workspaces.types.stop_workspaces_result
    import capo_workspaces.types.streaming_properties
    import capo_workspaces.types.subnet_ids
    import capo_workspaces.types.tag_key_list
    import capo_workspaces.types.tag_list
    import capo_workspaces.types.target_workspace_state
    import capo_workspaces.types.tenancy
    import capo_workspaces.types.terminate_workspace_requests
    import capo_workspaces.types.terminate_workspaces_pool_request
    import capo_workspaces.types.terminate_workspaces_pool_result
    import capo_workspaces.types.terminate_workspaces_pool_session_request
    import capo_workspaces.types.terminate_workspaces_pool_session_result
    import capo_workspaces.types.terminate_workspaces_request
    import capo_workspaces.types.terminate_workspaces_result
    import capo_workspaces.types.timeout_settings
    import capo_workspaces.types.timestamp
    import capo_workspaces.types.update_agentic_connector_activation_status_request
    import capo_workspaces.types.update_agentic_connector_activation_status_result
    import capo_workspaces.types.update_connect_client_add_in_request
    import capo_workspaces.types.update_connect_client_add_in_result
    import capo_workspaces.types.update_connection_alias_permission_request
    import capo_workspaces.types.update_connection_alias_permission_result
    import capo_workspaces.types.update_description
    import capo_workspaces.types.update_rules_of_ip_group_request
    import capo_workspaces.types.update_rules_of_ip_group_result
    import capo_workspaces.types.update_workspace_bundle_request
    import capo_workspaces.types.update_workspace_bundle_result
    import capo_workspaces.types.update_workspace_image_permission_request
    import capo_workspaces.types.update_workspace_image_permission_result
    import capo_workspaces.types.update_workspaces_pool_request
    import capo_workspaces.types.update_workspaces_pool_result
    import capo_workspaces.types.user_identity_type
    import capo_workspaces.types.user_name
    import capo_workspaces.types.user_storage
    import capo_workspaces.types.work_space_application_id
    import capo_workspaces.types.work_space_application_id_list
    import capo_workspaces.types.work_space_application_license_type
    import capo_workspaces.types.work_space_application_owner
    import capo_workspaces.types.work_space_associated_resource_type_list
    import capo_workspaces.types.workspace
    import capo_workspaces.types.workspace_access_properties
    import capo_workspaces.types.workspace_agentic_connector_id_list
    import capo_workspaces.types.workspace_agentic_context_id_list
    import capo_workspaces.types.workspace_bundle
    import capo_workspaces.types.workspace_bundle_description
    import capo_workspaces.types.workspace_bundle_name
    import capo_workspaces.types.workspace_creation_properties
    import capo_workspaces.types.workspace_directory
    import capo_workspaces.types.workspace_directory_description
    import capo_workspaces.types.workspace_directory_name
    import capo_workspaces.types.workspace_directory_name_list
    import capo_workspaces.types.workspace_enforced_policy_id
    import capo_workspaces.types.workspace_enforced_policy_list_summary
    import capo_workspaces.types.workspace_enforced_policy_lookup_id_list
    import capo_workspaces.types.workspace_iam_resource_id
    import capo_workspaces.types.workspace_id
    import capo_workspaces.types.workspace_id_list
    import capo_workspaces.types.workspace_image_description
    import capo_workspaces.types.workspace_image_id
    import capo_workspaces.types.workspace_image_id_list
    import capo_workspaces.types.workspace_image_ingestion_process
    import capo_workspaces.types.workspace_image_name
    import capo_workspaces.types.workspace_model_id_list
    import capo_workspaces.types.workspace_name
    import capo_workspaces.types.workspace_os_user_mode
    import capo_workspaces.types.workspace_properties
    import capo_workspaces.types.workspace_request_list
    import capo_workspaces.types.workspace_type
    import capo_workspaces.types.workspaces_pool_id
    import capo_workspaces.types.workspaces_pool_ids
    import capo_workspaces.types.workspaces_pool_name
    import capo_workspaces.types.workspaces_pool_user_id


class AsyncWorkSpacesClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    protocol: Literal["awsJson1_1", "rpcv2Cbor"]
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncWorkSpacesClient:
    """A client for the ``WorkSpaces`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        protocol: The wire protocol to call the service with. ``"rpcv2Cbor"`` needs the ``cbor`` extra.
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
        protocol: Literal["awsJson1_1", "rpcv2Cbor"] = "awsJson1_1",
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
        self._config = AsyncWorkSpacesClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "protocol": protocol,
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
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncWorkSpacesClientConfig = config_overrides or {}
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
            protocol=overrides.get(
                "protocol", self._config.get("protocol", "awsJson1_1")
            ),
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

    async def accept_account_link_invitation(
        self,
        *,
        link_id: "capo_workspaces.types.link_id.LinkId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        client_token: Optional["capo_workspaces.types.client_token.ClientToken"] = None,
    ) -> "capo_workspaces.types.accept_account_link_invitation_result.AcceptAccountLinkInvitationResult":
        """<p>Accepts the account link invitation.</p> <important> <p>There's currently no unlinking capability after you accept the account linking invitation.</p> </important>

        Args:
            link_id (str): <p>The identifier of the account link.</p>
            client_token (str, optional): <p>A string of up to 64 ASCII characters that Amazon WorkSpaces uses to ensure idempotent creation.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.internal_server_exception.InternalServerException: <p>An unexpected server error occurred. Retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.accept_account_link_invitation_request.AcceptAccountLinkInvitationRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.accept_account_link_invitation_result.AcceptAccountLinkInvitationResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.accept_account_link_invitation

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.accept_account_link_invitation.async_accept_account_link_invitation(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.accept_account_link_invitation

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.accept_account_link_invitation.async_accept_account_link_invitation(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AcceptAccountLinkInvitation")
        )
        input_: capo_workspaces.types.accept_account_link_invitation_request.AcceptAccountLinkInvitationRequest = {
            "link_id": link_id
        }
        if client_token is not None:
            input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_account_models(
        self,
        *,
        model_ids: "capo_workspaces.types.account_model_id_list.AccountModelIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.associate_account_models_result.AssociateAccountModelsResult":
        """<p>Adds models from the supported model catalog to your account's model list. The operation ignores models that are already on the list. You can specify up to 25 models in a request. If a model isn't in the supported model catalog, the operation returns an error. If the request would exceed the maximum number of models on your account's model list, the operation returns <code>ServiceQuotaExceededException</code>.</p>

        Args:
            model_ids (list[str]): <p>The identifiers of the models to add to your account's model list.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce the number of resources in your request.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Adding models to an account's model list
            The following example adds three models to the account's model list.

            >>> await client.associate_account_models(model_ids=['anthropic.claude-sonnet-5-5', 'anthropic.claude-opus-5-5', 'anthropic.claude-haiku-5-5'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.associate_account_models_request.AssociateAccountModelsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.associate_account_models_result.AssociateAccountModelsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.associate_account_models

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.associate_account_models.async_associate_account_models(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_account_models

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_account_models.async_associate_account_models(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateAccountModels")
        )
        input_: capo_workspaces.types.associate_account_models_request.AssociateAccountModelsRequest = {
            "model_ids": model_ids
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_agent_enforced_policy(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        policy_id: "capo_workspaces.types.agent_enforced_policy_id.AgentEnforcedPolicyId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.associate_agent_enforced_policy_result.AssociateAgentEnforcedPolicyResult":
        """<p>Associates an agent-enforced policy with the specified WorkSpace, replacing its current agent-enforced policy. If the WorkSpace can't apply the policy, the policy stays associated and the operation returns <code>PolicyApplyFailedException</code>. If the WorkSpace is in a state that doesn't allow the change, the policy is being deleted, or another request changed the WorkSpace's agent-enforced policy at the same time, the operation returns <code>ConflictException</code>.</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>
            policy_id (str): <p>The identifier of the policy.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.policy_apply_failed_exception.PolicyApplyFailedException: <p>The service associated the enforced policy, but it couldn't apply it: the WorkSpace or its agent rejected it, or the service couldn't deliver it to the WorkSpace. Don't retry. Fix the policy and associate it again. To see why, call <code>GetAgenticWorkspaceConfiguration</code>.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Applying an agent-enforced policy to a WorkSpace
            The following example applies an agent-enforced policy to a WorkSpace.

            >>> await client.associate_agent_enforced_policy(workspace_id='ws-dk1example1', policy_id='wsae-a1b2c3d4')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.associate_agent_enforced_policy_request.AssociateAgentEnforcedPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.associate_agent_enforced_policy_result.AssociateAgentEnforcedPolicyResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.associate_agent_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.associate_agent_enforced_policy.async_associate_agent_enforced_policy(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_agent_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_agent_enforced_policy.async_associate_agent_enforced_policy(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateAgentEnforcedPolicy")
        )
        input_: capo_workspaces.types.associate_agent_enforced_policy_request.AssociateAgentEnforcedPolicyRequest = {
            "workspace_id": workspace_id,
            "policy_id": policy_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_connection_alias(
        self,
        *,
        alias_id: "capo_workspaces.types.connection_alias_id.ConnectionAliasId",
        resource_id: "capo_workspaces.types.non_empty_string.NonEmptyString",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.associate_connection_alias_result.AssociateConnectionAliasResult":
        """<p>Associates the specified connection alias with the specified directory to enable cross-Region redirection. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/cross-region-redirection.html"> Cross-Region Redirection for Amazon WorkSpaces</a>.</p> <note> <p>Before performing this operation, call <a href="https://docs.aws.amazon.com/workspaces/latest/api/API_DescribeConnectionAliases.html"> DescribeConnectionAliases</a> to make sure that the current state of the connection alias is <code>CREATED</code>.</p> </note>

        Args:
            alias_id (str): <p>The identifier of the connection alias.</p>
            resource_id (str): <p>The identifier of the directory to associate the connection alias with.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_associated_exception.ResourceAssociatedException: <p>The resource is associated with a directory.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.associate_connection_alias_request.AssociateConnectionAliasRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.associate_connection_alias_result.AssociateConnectionAliasResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.associate_connection_alias

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.associate_connection_alias.async_associate_connection_alias(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_connection_alias

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_connection_alias.async_associate_connection_alias(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateConnectionAlias")
        )
        input_: capo_workspaces.types.associate_connection_alias_request.AssociateConnectionAliasRequest = {
            "alias_id": alias_id,
            "resource_id": resource_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_ip_groups(
        self,
        *,
        directory_id: "capo_workspaces.types.directory_id.DirectoryId",
        group_ids: "capo_workspaces.types.ip_group_id_list.IpGroupIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.associate_ip_groups_result.AssociateIpGroupsResult":
        """<p>Associates the specified IP access control group with the specified directory.</p>

        Args:
            directory_id (str): <p>The identifier of the directory.</p>
            group_ids (list[str]): <p>The identifiers of one or more IP access control groups.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.associate_ip_groups_request.AssociateIpGroupsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.associate_ip_groups_result.AssociateIpGroupsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.associate_ip_groups

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.associate_ip_groups.async_associate_ip_groups(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_ip_groups

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_ip_groups.async_associate_ip_groups(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateIpGroups")
        )
        input_: capo_workspaces.types.associate_ip_groups_request.AssociateIpGroupsRequest = {
            "directory_id": directory_id,
            "group_ids": group_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_workspace_agentic_connectors(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        agentic_connector_ids: "capo_workspaces.types.workspace_agentic_connector_id_list.WorkspaceAgenticConnectorIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.associate_workspace_agentic_connectors_result.AssociateWorkspaceAgenticConnectorsResult":
        """<p>Associates agentic connectors with the specified WorkSpace. The operation ignores connectors that are already associated with the WorkSpace. The connectors must be activated for your account. To activate a connector, call <code>UpdateAgenticConnectorActivationStatus</code>. A WorkSpace can have up to 25 connectors. If the request would exceed this limit, the operation returns <code>ServiceQuotaExceededException</code>.</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>
            agentic_connector_ids (list[str]): <p>The identifiers of the connectors to associate.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce the number of resources in your request.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Adding a connector to a WorkSpace
            The following example adds an activated connector to an agentic WorkSpace.

            >>> await client.associate_workspace_agentic_connectors(workspace_id='ws-dk1example1', agentic_connector_ids=['wsacn-jira'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.associate_workspace_agentic_connectors_request.AssociateWorkspaceAgenticConnectorsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.associate_workspace_agentic_connectors_result.AssociateWorkspaceAgenticConnectorsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.associate_workspace_agentic_connectors

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.associate_workspace_agentic_connectors.async_associate_workspace_agentic_connectors(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_workspace_agentic_connectors

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_workspace_agentic_connectors.async_associate_workspace_agentic_connectors(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateWorkspaceAgenticConnectors")
        )
        input_: capo_workspaces.types.associate_workspace_agentic_connectors_request.AssociateWorkspaceAgenticConnectorsRequest = {
            "workspace_id": workspace_id,
            "agentic_connector_ids": agentic_connector_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_workspace_agentic_contexts(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        agentic_context_ids: "capo_workspaces.types.workspace_agentic_context_id_list.WorkspaceAgenticContextIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.associate_workspace_agentic_contexts_result.AssociateWorkspaceAgenticContextsResult":
        """<p>Associates agentic contexts with the specified WorkSpace. The operation ignores contexts that are already associated with the WorkSpace. A WorkSpace can have up to 50 contexts. If the request would exceed this limit, the operation returns <code>ServiceQuotaExceededException</code>.</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>
            agentic_context_ids (list[str]): <p>The identifiers of the contexts to associate.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce the number of resources in your request.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Adding a context to a WorkSpace
            The following example adds a context to an agentic WorkSpace.

            >>> await client.associate_workspace_agentic_contexts(workspace_id='ws-dk1example1', agentic_context_ids=['wsactx-e5f6g7h8'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.associate_workspace_agentic_contexts_request.AssociateWorkspaceAgenticContextsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.associate_workspace_agentic_contexts_result.AssociateWorkspaceAgenticContextsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.associate_workspace_agentic_contexts

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.associate_workspace_agentic_contexts.async_associate_workspace_agentic_contexts(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_workspace_agentic_contexts

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_workspace_agentic_contexts.async_associate_workspace_agentic_contexts(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateWorkspaceAgenticContexts")
        )
        input_: capo_workspaces.types.associate_workspace_agentic_contexts_request.AssociateWorkspaceAgenticContextsRequest = {
            "workspace_id": workspace_id,
            "agentic_context_ids": agentic_context_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_workspace_application(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        application_id: "capo_workspaces.types.work_space_application_id.WorkSpaceApplicationId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.associate_workspace_application_result.AssociateWorkspaceApplicationResult":
        """<p>Associates the specified application to the specified WorkSpace.</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>
            application_id (str): <p>The identifier of the application.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.application_not_supported_exception.ApplicationNotSupportedException: <p>The specified application is not supported.</p>
            capo_workspaces.errors.compute_not_compatible_exception.ComputeNotCompatibleException: <p>The compute type of the WorkSpace is not compatible with the application.</p>
            capo_workspaces.errors.incompatible_applications_exception.IncompatibleApplicationsException: <p>The specified application is not compatible with the resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operating_system_not_compatible_exception.OperatingSystemNotCompatibleException: <p>The operating system of the WorkSpace is not compatible with the application.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_workspaces.errors.resource_in_use_exception.ResourceInUseException: <p>The specified resource is currently in use.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.associate_workspace_application_request.AssociateWorkspaceApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.associate_workspace_application_result.AssociateWorkspaceApplicationResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.associate_workspace_application

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.associate_workspace_application.async_associate_workspace_application(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_workspace_application

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_workspace_application.async_associate_workspace_application(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateWorkspaceApplication")
        )
        input_: capo_workspaces.types.associate_workspace_application_request.AssociateWorkspaceApplicationRequest = {
            "workspace_id": workspace_id,
            "application_id": application_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_workspace_enforced_policy(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        policy_id: "capo_workspaces.types.workspace_enforced_policy_id.WorkspaceEnforcedPolicyId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.associate_workspace_enforced_policy_result.AssociateWorkspaceEnforcedPolicyResult":
        """<p>Associates a WorkSpace-enforced policy with the specified WorkSpace, replacing its current WorkSpace-enforced policy. If the WorkSpace can't apply the policy, the policy stays associated and the operation returns <code>PolicyApplyFailedException</code>. If the WorkSpace is in a state that doesn't allow the change, the policy is being deleted, or another request changed the WorkSpace's WorkSpace-enforced policy at the same time, the operation returns <code>ConflictException</code>.</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>
            policy_id (str): <p>The identifier of the policy.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.policy_apply_failed_exception.PolicyApplyFailedException: <p>The service associated the enforced policy, but it couldn't apply it: the WorkSpace or its agent rejected it, or the service couldn't deliver it to the WorkSpace. Don't retry. Fix the policy and associate it again. To see why, call <code>GetAgenticWorkspaceConfiguration</code>.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Applying a WorkSpace-enforced policy to a WorkSpace
            The following example applies a WorkSpace-enforced policy to a WorkSpace.

            >>> await client.associate_workspace_enforced_policy(workspace_id='ws-dk1example1', policy_id='wsep-a1b2c3d4')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.associate_workspace_enforced_policy_request.AssociateWorkspaceEnforcedPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.associate_workspace_enforced_policy_result.AssociateWorkspaceEnforcedPolicyResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.associate_workspace_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.associate_workspace_enforced_policy.async_associate_workspace_enforced_policy(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_workspace_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_workspace_enforced_policy.async_associate_workspace_enforced_policy(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateWorkspaceEnforcedPolicy")
        )
        input_: capo_workspaces.types.associate_workspace_enforced_policy_request.AssociateWorkspaceEnforcedPolicyRequest = {
            "workspace_id": workspace_id,
            "policy_id": policy_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_workspace_models(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        model_ids: "capo_workspaces.types.workspace_model_id_list.WorkspaceModelIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.associate_workspace_models_result.AssociateWorkspaceModelsResult":
        """<p>Associates models with the specified WorkSpace. The models must be on your account's model list. The operation ignores models that are already associated with the WorkSpace. A WorkSpace can have up to 25 models. If the request would exceed this limit, the operation returns <code>ServiceQuotaExceededException</code>.</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>
            model_ids (list[str]): <p>The identifiers of the models to associate.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce the number of resources in your request.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Adding a model to a WorkSpace
            The following example adds a model to an agentic WorkSpace. The model must already be on your account's model list. To add it, call AssociateAccountModels.

            >>> await client.associate_workspace_models(workspace_id='ws-dk1example1', model_ids=['anthropic.claude-opus-5-5'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.associate_workspace_models_request.AssociateWorkspaceModelsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.associate_workspace_models_result.AssociateWorkspaceModelsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.associate_workspace_models

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.associate_workspace_models.async_associate_workspace_models(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_workspace_models

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.associate_workspace_models.async_associate_workspace_models(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateWorkspaceModels")
        )
        input_: capo_workspaces.types.associate_workspace_models_request.AssociateWorkspaceModelsRequest = {
            "workspace_id": workspace_id,
            "model_ids": model_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def authorize_ip_rules(
        self,
        *,
        group_id: "capo_workspaces.types.ip_group_id.IpGroupId",
        user_rules: "capo_workspaces.types.ip_rule_list.IpRuleList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.authorize_ip_rules_result.AuthorizeIpRulesResult":
        """<p>Adds one or more rules to the specified IP access control group.</p> <p>This action gives users permission to access their WorkSpaces from the CIDR address ranges specified in the rules.</p>

        Args:
            group_id (str): <p>The identifier of the group.</p>
            user_rules (list[capo_workspaces.types.ip_rule_item.IpRuleItem]): <p>The rules to add to the group.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.authorize_ip_rules_request.AuthorizeIpRulesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.authorize_ip_rules_result.AuthorizeIpRulesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.authorize_ip_rules

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.authorize_ip_rules.async_authorize_ip_rules(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.authorize_ip_rules

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.authorize_ip_rules.async_authorize_ip_rules(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AuthorizeIpRules")
        )
        input_: capo_workspaces.types.authorize_ip_rules_request.AuthorizeIpRulesRequest = {
            "group_id": group_id,
            "user_rules": user_rules,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_agent_enforced_policy(
        self,
        *,
        policy_ids: "capo_workspaces.types.agent_enforced_policy_lookup_id_list.AgentEnforcedPolicyLookupIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.batch_get_agent_enforced_policy_result.BatchGetAgentEnforcedPolicyResult":
        """<p>Describes the specified agent-enforced policies.</p>

        Args:
            policy_ids (list[str]): <p>The identifiers of the policies to describe. If you specify an identifier more than once, the response includes it only once.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Getting an agent-enforced policy
            The following example gets an agent-enforced policy, including its policy document.

            >>> await client.batch_get_agent_enforced_policy(policy_ids=['wsae-a1b2c3d4'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.batch_get_agent_enforced_policy_request.BatchGetAgentEnforcedPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.batch_get_agent_enforced_policy_result.BatchGetAgentEnforcedPolicyResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.batch_get_agent_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.batch_get_agent_enforced_policy.async_batch_get_agent_enforced_policy(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.batch_get_agent_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.batch_get_agent_enforced_policy.async_batch_get_agent_enforced_policy(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_workspaces.types.batch_get_agent_enforced_policy_result.BatchGetAgentEnforcedPolicyResult",
        ) -> dict[str, Any]:
            import capo_workspaces.types.batch_get_agent_enforced_policy_result

            return capo_workspaces.types.batch_get_agent_enforced_policy_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "BatchGetAgentEnforcedPolicy", redact_output=_redact_output
            ),
        )
        input_: capo_workspaces.types.batch_get_agent_enforced_policy_request.BatchGetAgentEnforcedPolicyRequest = {
            "policy_ids": policy_ids
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_agentic_connector(
        self,
        *,
        agentic_connector_ids: "capo_workspaces.types.agentic_connector_lookup_id_list.AgenticConnectorLookupIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.batch_get_agentic_connector_result.BatchGetAgenticConnectorResult":
        """<p>Describes the specified agentic connectors.</p>

        Args:
            agentic_connector_ids (list[str]): <p>The identifiers of the connectors to describe. If you specify an identifier more than once, the response includes it only once.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Getting details for a connector
            The following example gets the configuration of a connector.

            >>> await client.batch_get_agentic_connector(agentic_connector_ids=['wsacn-github'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.batch_get_agentic_connector_request.BatchGetAgenticConnectorRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.batch_get_agentic_connector_result.BatchGetAgenticConnectorResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.batch_get_agentic_connector

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.batch_get_agentic_connector.async_batch_get_agentic_connector(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.batch_get_agentic_connector

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.batch_get_agentic_connector.async_batch_get_agentic_connector(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetAgenticConnector")
        )
        input_: capo_workspaces.types.batch_get_agentic_connector_request.BatchGetAgenticConnectorRequest = {
            "agentic_connector_ids": agentic_connector_ids
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_agentic_context_metadata(
        self,
        *,
        agentic_context_ids: "capo_workspaces.types.agentic_context_lookup_id_list.AgenticContextLookupIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.batch_get_agentic_context_metadata_result.BatchGetAgenticContextMetadataResult":
        """<p>Describes the specified agentic contexts, without their bodies. To get the body of a context, call <code>GetAgenticContext</code>. If you don't have permission to describe any one of the specified contexts, the operation returns <code>AccessDeniedException</code> and no results.</p>

        Args:
            agentic_context_ids (list[str]): <p>The identifiers of the contexts to describe. If you specify an identifier more than once, the response includes it only once.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Getting metadata for several contexts
            The following example gets the metadata, without the body, of two contexts.

            >>> await client.batch_get_agentic_context_metadata(agentic_context_ids=['wsactx-a1b2c3d4', 'wsactx-e5f6g7h8'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.batch_get_agentic_context_metadata_request.BatchGetAgenticContextMetadataRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.batch_get_agentic_context_metadata_result.BatchGetAgenticContextMetadataResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.batch_get_agentic_context_metadata

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.batch_get_agentic_context_metadata.async_batch_get_agentic_context_metadata(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.batch_get_agentic_context_metadata

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.batch_get_agentic_context_metadata.async_batch_get_agentic_context_metadata(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetAgenticContextMetadata")
        )
        input_: capo_workspaces.types.batch_get_agentic_context_metadata_request.BatchGetAgenticContextMetadataRequest = {
            "agentic_context_ids": agentic_context_ids
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_agentic_persona_configuration(
        self,
        *,
        agentic_persona_configuration_ids: "capo_workspaces.types.agentic_persona_configuration_lookup_id_list.AgenticPersonaConfigurationLookupIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.batch_get_agentic_persona_configuration_result.BatchGetAgenticPersonaConfigurationResult":
        """<p>Describes the specified agentic persona configurations. If you don't have permission to describe any one of the specified persona configurations, the operation returns <code>AccessDeniedException</code> and no results.</p>

        Args:
            agentic_persona_configuration_ids (list[str]): <p>The identifiers of the persona configurations to describe. If you specify an identifier more than once, the response includes it only once.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Getting a persona configuration
            The following example gets a persona configuration.

            >>> await client.batch_get_agentic_persona_configuration(agentic_persona_configuration_ids=['wsapc-a1b2c3d4'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.batch_get_agentic_persona_configuration_request.BatchGetAgenticPersonaConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.batch_get_agentic_persona_configuration_result.BatchGetAgenticPersonaConfigurationResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.batch_get_agentic_persona_configuration

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.batch_get_agentic_persona_configuration.async_batch_get_agentic_persona_configuration(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.batch_get_agentic_persona_configuration

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.batch_get_agentic_persona_configuration.async_batch_get_agentic_persona_configuration(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetAgenticPersonaConfiguration")
        )
        input_: capo_workspaces.types.batch_get_agentic_persona_configuration_request.BatchGetAgenticPersonaConfigurationRequest = {
            "agentic_persona_configuration_ids": agentic_persona_configuration_ids
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_agent_runtime(
        self,
        *,
        agent_runtime_ids: "capo_workspaces.types.agent_runtime_lookup_id_list.AgentRuntimeLookupIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.batch_get_agent_runtime_result.BatchGetAgentRuntimeResult":
        """<p>Describes the specified agent runtimes.</p>

        Args:
            agent_runtime_ids (list[str]): <p>The identifiers of the agent runtimes to describe. If you specify an identifier more than once, the response includes it only once.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Getting details for an agent runtime
            The following example gets the name of an agent runtime.

            >>> await client.batch_get_agent_runtime(agent_runtime_ids=['wsart-claudecode'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.batch_get_agent_runtime_request.BatchGetAgentRuntimeRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.batch_get_agent_runtime_result.BatchGetAgentRuntimeResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.batch_get_agent_runtime

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.batch_get_agent_runtime.async_batch_get_agent_runtime(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.batch_get_agent_runtime

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.batch_get_agent_runtime.async_batch_get_agent_runtime(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetAgentRuntime")
        )
        input_: capo_workspaces.types.batch_get_agent_runtime_request.BatchGetAgentRuntimeRequest = {
            "agent_runtime_ids": agent_runtime_ids
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_model(
        self,
        *,
        model_ids: "capo_workspaces.types.model_lookup_id_list.ModelLookupIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.batch_get_model_result.BatchGetModelResult":
        """<p>Describes the specified models from the supported model catalog.</p>

        Args:
            model_ids (list[str]): <p>The identifiers of the models to describe. If you specify an identifier more than once, the response includes it only once.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Getting details for several models
            The following example gets two models. The second model ID doesn't exist, so it's returned in Errors.

            >>> await client.batch_get_model(model_ids=['anthropic.claude-sonnet-5-5', 'example.unknown-model'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.batch_get_model_request.BatchGetModelRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.batch_get_model_result.BatchGetModelResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.batch_get_model

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.batch_get_model.async_batch_get_model(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.batch_get_model

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.batch_get_model.async_batch_get_model(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetModel")
        )
        input_: capo_workspaces.types.batch_get_model_request.BatchGetModelRequest = {
            "model_ids": model_ids
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_workspace_enforced_policy(
        self,
        *,
        policy_ids: "capo_workspaces.types.workspace_enforced_policy_lookup_id_list.WorkspaceEnforcedPolicyLookupIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.batch_get_workspace_enforced_policy_result.BatchGetWorkspaceEnforcedPolicyResult":
        """<p>Describes the specified WorkSpace-enforced policies.</p>

        Args:
            policy_ids (list[str]): <p>The identifiers of the policies to describe. If you specify an identifier more than once, the response includes it only once.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Getting a WorkSpace-enforced policy
            The following example gets a WorkSpace-enforced policy, including its policy document.

            >>> await client.batch_get_workspace_enforced_policy(policy_ids=['wsep-a1b2c3d4'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.batch_get_workspace_enforced_policy_request.BatchGetWorkspaceEnforcedPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.batch_get_workspace_enforced_policy_result.BatchGetWorkspaceEnforcedPolicyResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.batch_get_workspace_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.batch_get_workspace_enforced_policy.async_batch_get_workspace_enforced_policy(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.batch_get_workspace_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.batch_get_workspace_enforced_policy.async_batch_get_workspace_enforced_policy(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_workspaces.types.batch_get_workspace_enforced_policy_result.BatchGetWorkspaceEnforcedPolicyResult",
        ) -> dict[str, Any]:
            import capo_workspaces.types.batch_get_workspace_enforced_policy_result

            return capo_workspaces.types.batch_get_workspace_enforced_policy_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "BatchGetWorkspaceEnforcedPolicy", redact_output=_redact_output
            ),
        )
        input_: capo_workspaces.types.batch_get_workspace_enforced_policy_request.BatchGetWorkspaceEnforcedPolicyRequest = {
            "policy_ids": policy_ids
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def copy_workspace_image(
        self,
        *,
        name: "capo_workspaces.types.workspace_image_name.WorkspaceImageName",
        source_image_id: "capo_workspaces.types.workspace_image_id.WorkspaceImageId",
        source_region: "capo_workspaces.types.region.Region",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        description: Optional[
            "capo_workspaces.types.workspace_image_description.WorkspaceImageDescription"
        ] = None,
        tags: Optional["capo_workspaces.types.tag_list.TagList"] = None,
    ) -> "capo_workspaces.types.copy_workspace_image_result.CopyWorkspaceImageResult":
        """<p>Copies the specified image from the specified Region to the current Region. For more information about copying images, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/copy-custom-image.html"> Copy a Custom WorkSpaces Image</a>.</p> <p>In the China (Ningxia) Region, you can copy images only within the same Region.</p> <p>In Amazon Web Services GovCloud (US), to copy images to and from other Regions, contact Amazon Web Services Support.</p> <important> <p>Before copying a shared image, be sure to verify that it has been shared from the correct Amazon Web Services account. To determine if an image has been shared and to see the ID of the Amazon Web Services account that owns an image, use the <a href="https://docs.aws.amazon.com/workspaces/latest/api/API_DescribeWorkspaceImages.html">DescribeWorkSpaceImages</a> and <a href="https://docs.aws.amazon.com/workspaces/latest/api/API_DescribeWorkspaceImagePermissions.html">DescribeWorkspaceImagePermissions</a> API operations. </p> </important>

        Args:
            name (str): <p>The name of the image.</p>
            description (str, optional): <p>A description of the image.</p>
            source_image_id (str): <p>The identifier of the source image.</p>
            source_region (str): <p>The identifier of the source Region.</p>
            tags (list[capo_workspaces.types.tag.Tag], optional): <p>The tags for the image.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.resource_unavailable_exception.ResourceUnavailableException: <p>The specified resource is not available.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.copy_workspace_image_request.CopyWorkspaceImageRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.copy_workspace_image_result.CopyWorkspaceImageResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.copy_workspace_image

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.copy_workspace_image.async_copy_workspace_image(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.copy_workspace_image

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.copy_workspace_image.async_copy_workspace_image(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CopyWorkspaceImage")
        )
        input_: capo_workspaces.types.copy_workspace_image_request.CopyWorkspaceImageRequest = {
            "name": name,
            "source_image_id": source_image_id,
            "source_region": source_region,
        }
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

    async def create_account_link_invitation(
        self,
        *,
        target_account_id: "capo_workspaces.types.aws_account.AwsAccount",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        client_token: Optional["capo_workspaces.types.client_token.ClientToken"] = None,
    ) -> "capo_workspaces.types.create_account_link_invitation_result.CreateAccountLinkInvitationResult":
        """<p>Creates the account link invitation.</p>

        Args:
            target_account_id (str): <p>The identifier of the target account.</p>
            client_token (str, optional): <p>A string of up to 64 ASCII characters that Amazon WorkSpaces uses to ensure idempotent creation.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.internal_server_exception.InternalServerException: <p>An unexpected server error occurred. Retry your request.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.create_account_link_invitation_request.CreateAccountLinkInvitationRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.create_account_link_invitation_result.CreateAccountLinkInvitationResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.create_account_link_invitation

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.create_account_link_invitation.async_create_account_link_invitation(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_account_link_invitation

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_account_link_invitation.async_create_account_link_invitation(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAccountLinkInvitation")
        )
        input_: capo_workspaces.types.create_account_link_invitation_request.CreateAccountLinkInvitationRequest = {
            "target_account_id": target_account_id
        }
        if client_token is not None:
            input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_agent_enforced_policy(
        self,
        *,
        name: "capo_workspaces.types.enforced_policy_name.EnforcedPolicyName",
        policy_body: "capo_workspaces.types.enforced_policy_body.EnforcedPolicyBody",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        client_token: Optional[
            "capo_workspaces.types.idempotency_token.IdempotencyToken"
        ] = None,
        tags: Optional["capo_workspaces.types.tag_list.TagList"] = None,
    ) -> "capo_workspaces.types.create_agent_enforced_policy_result.CreateAgentEnforcedPolicyResult":
        """<p>Creates an agent-enforced policy, which the agent on the WorkSpace applies. The name must be unique among the agent-enforced policies in your account. If it isn't, the operation returns <code>ConflictException</code>, and its <code>ResourceId</code> identifies the existing policy. If your account would exceed its maximum number of agent-enforced policies, the operation returns <code>ServiceQuotaExceededException</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request with the same parameters, the service returns the result of that request and doesn't create another agent-enforced policy.</p> <p>If you reuse the token with different parameters, the operation returns <code>ValidationException</code>. If you deleted the policy created with this token, the operation returns <code>ConflictException</code>.</p>
            name (str): <p>The name of the agent-enforced policy.</p>
            policy_body (str): <p>Specifies the policy document, in JSON format, that defines the enforced policy. It can be up to 65,536 characters long and can't contain control characters other than tab, line feed, and carriage return.</p>
            tags (list[capo_workspaces.types.tag.Tag], optional): <p>The tags to add to the agent-enforced policy. Each tag key can appear only once.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce the number of resources in your request.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Creating an agent-enforced policy
            The following example creates an agent-enforced policy that blocks user-installed extensions.

            >>> await client.create_agent_enforced_policy(client_token='a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', name='no-user-extensions', policy_body='{"allowUserExtensions":false}')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.create_agent_enforced_policy_request.CreateAgentEnforcedPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.create_agent_enforced_policy_result.CreateAgentEnforcedPolicyResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.create_agent_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.create_agent_enforced_policy.async_create_agent_enforced_policy(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_agent_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_agent_enforced_policy.async_create_agent_enforced_policy(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_workspaces.types.create_agent_enforced_policy_request.CreateAgentEnforcedPolicyRequest",
        ) -> dict[str, Any]:
            import capo_workspaces.types.create_agent_enforced_policy_request

            return capo_workspaces.types.create_agent_enforced_policy_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateAgentEnforcedPolicy", redact_input=_redact_input),
        )
        input_: capo_workspaces.types.create_agent_enforced_policy_request.CreateAgentEnforcedPolicyRequest = {
            "name": name,
            "policy_body": policy_body,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_agentic_context(
        self,
        *,
        name: "capo_workspaces.types.agentic_context_name.AgenticContextName",
        context_type: "capo_workspaces.types.agentic_context_type.AgenticContextType",
        target_file_path: "capo_workspaces.types.agentic_context_target_file_path.AgenticContextTargetFilePath",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        client_token: Optional[
            "capo_workspaces.types.idempotency_token.IdempotencyToken"
        ] = None,
        description: Optional[
            "capo_workspaces.types.agentic_context_description.AgenticContextDescription"
        ] = None,
        context_body: Optional[
            "capo_workspaces.types.agentic_context_body.AgenticContextBody"
        ] = None,
        tags: Optional["capo_workspaces.types.tag_list.TagList"] = None,
    ) -> (
        "capo_workspaces.types.create_agentic_context_result.CreateAgenticContextResult"
    ):
        r"""<p>Creates an agentic context, which is Markdown content that the service writes to a file on the WorkSpace for the agent to use. The name must be unique among the contexts in your account. If it isn't, the operation returns <code>ConflictException</code>, and its <code>ResourceId</code> identifies the existing context. If the tags would exceed the limit of 50 tags per resource, the operation returns <code>ServiceQuotaExceededException</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request with the same parameters, the service returns the result of that request and doesn't create another context.</p> <p>If you reuse the token with different parameters, the operation returns <code>ValidationException</code>. If you deleted the context created with this token, the operation returns <code>ResourceNotFoundException</code>.</p>
            name (str): <p>The name of the context.</p>
            description (str, optional): <p>The description of the context.</p>
            context_type (capo_workspaces.types.agentic_context_type.AgenticContextType): <p>The type of the context. Valid values:</p> <ul> <li> <p> <code>STEERING</code> – Guidance that shapes how the agent behaves.</p> </li> <li> <p> <code>SKILL</code> – A reusable capability that the agent can use.</p> </li> <li> <p> <code>WORKFLOW</code> – A multi-step procedure that the agent follows.</p> </li> </ul>
            target_file_path (str): <p>The name of the Markdown file that the context is written to on the WorkSpace, for example <code>code-review.md</code>. This is a file name, not a path. It can contain letters, digits, periods (.), underscores (_), and hyphens (-), can be 1–255 characters long, and can't be <code>.</code> or <code>..</code>.</p>
            context_body (str, optional): <p>The Markdown content of the context, up to 1 MiB of UTF-8 text. Currently, you must specify this field.</p>
            tags (list[capo_workspaces.types.tag.Tag], optional): <p>The tags to add to the context. Each tag key can appear only once.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce the number of resources in your request.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Creating a steering context
            The following example creates a steering context that agents read from the file coding-standards.md.

            >>> await client.create_agentic_context(client_token='a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', name='coding-standards', description='Team coding standards for agents.', context_type='STEERING', target_file_path='coding-standards.md', context_body='# Coding standards\n\nWrite unit tests for every change.', tags=[{'Key': 'team', 'Value': 'platform'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.create_agentic_context_request.CreateAgenticContextRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.create_agentic_context_result.CreateAgenticContextResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.create_agentic_context

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.create_agentic_context.async_create_agentic_context(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_agentic_context

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_agentic_context.async_create_agentic_context(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_workspaces.types.create_agentic_context_request.CreateAgenticContextRequest",
        ) -> dict[str, Any]:
            import capo_workspaces.types.create_agentic_context_request

            return (
                capo_workspaces.types.create_agentic_context_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateAgenticContext", redact_input=_redact_input),
        )
        input_: capo_workspaces.types.create_agentic_context_request.CreateAgenticContextRequest = {
            "name": name,
            "context_type": context_type,
            "target_file_path": target_file_path,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if context_body is not None:
            input_["context_body"] = context_body
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_agentic_persona_configuration(
        self,
        *,
        name: "capo_workspaces.types.agentic_persona_configuration_name.AgenticPersonaConfigurationName",
        model_ids: "capo_workspaces.types.agentic_model_id_list.AgenticModelIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        client_token: Optional[
            "capo_workspaces.types.idempotency_token.IdempotencyToken"
        ] = None,
        description: Optional[
            "capo_workspaces.types.agentic_persona_configuration_description.AgenticPersonaConfigurationDescription"
        ] = None,
        agentic_connector_ids: Optional[
            "capo_workspaces.types.agentic_connector_id_list.AgenticConnectorIdList"
        ] = None,
        agentic_context_ids: Optional[
            "capo_workspaces.types.agentic_context_id_list.AgenticContextIdList"
        ] = None,
        workspace_enforced_policy_id: Optional[
            "capo_workspaces.types.workspace_enforced_policy_id.WorkspaceEnforcedPolicyId"
        ] = None,
        agent_enforced_policy_id: Optional[
            "capo_workspaces.types.agent_enforced_policy_id.AgentEnforcedPolicyId"
        ] = None,
        agentic_management_mode: Optional[
            "capo_workspaces.types.agentic_management_mode.AgenticManagementMode"
        ] = None,
        tags: Optional["capo_workspaces.types.tag_list.TagList"] = None,
    ) -> "capo_workspaces.types.create_agentic_persona_configuration_result.CreateAgenticPersonaConfigurationResult":
        """<p>Creates an Amazon WorkSpaces agentic persona configuration with the specified models, connectors, contexts, and enforced policies. The name must be unique among the persona configurations in your account.</p> <p>If the name is in use, the operation returns <code>ConflictException</code>, and its <code>ResourceId</code> identifies the existing persona configuration. If you exceed the persona or tag limit, it returns <code>ServiceQuotaExceededException</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request with the same parameters, the service returns the result of that request and doesn't create another persona configuration.</p> <p>If you reuse the token with different parameters, the operation returns <code>ValidationException</code>. If you deleted the persona configuration created with this token, the operation returns <code>ResourceNotFoundException</code>.</p>
            name (str): <p>The name of the persona configuration.</p>
            description (str, optional): <p>The description of the persona configuration.</p>
            model_ids (list[str]): <p>The identifiers of the models that WorkSpaces created with this configuration can use. Specify 1–25 models. The models must be on your account's model list.</p>
            agentic_connector_ids (list[str], optional): <p>The identifiers of the connectors to add to WorkSpaces created with this configuration. The connectors must be activated for your account.</p>
            agentic_context_ids (list[str], optional): <p>The identifiers of the contexts to add to WorkSpaces created with this configuration.</p>
            workspace_enforced_policy_id (str, optional): <p>The identifier of the WorkSpace-enforced policy to apply to WorkSpaces created with this configuration.</p>
            agent_enforced_policy_id (str, optional): <p>The identifier of the agent-enforced policy to apply to WorkSpaces created with this configuration.</p>
            agentic_management_mode (capo_workspaces.types.agentic_management_mode.AgenticManagementMode, optional): <p>The management mode of WorkSpaces that you create with this persona configuration. The management mode specifies who manages the agent. Valid values:</p> <ul> <li> <p> <code>AMAZON_MANAGED</code> – WorkSpaces applies the configuration's models, connectors, contexts, and policies to the WorkSpace, and routes the agent's model requests through the WorkSpaces gateway.</p> </li> <li> <p> <code>SELF_MANAGED</code> – You manage how the agent is configured and used, and users sign in with the methods that you allow. WorkSpaces stores the configuration but doesn't apply any of it or use the WorkSpaces gateway. WorkSpaces that you create with this configuration don't enforce its WorkSpace-enforced or agent-enforced policies.</p> </li> </ul> <p>If you don't specify a management mode, the persona configuration is <code>AMAZON_MANAGED</code>.</p> <p>You can't change the management mode after you create the configuration.</p>
            tags (list[capo_workspaces.types.tag.Tag], optional): <p>The tags to add to the persona configuration.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce the number of resources in your request.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Creating a persona configuration
            The following example creates a persona configuration with two models, a connector, a context, and both enforced policies.

            >>> await client.create_agentic_persona_configuration(client_token='a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', name='backend-developer', description='Persona for backend developers.', model_ids=['anthropic.claude-sonnet-5-5', 'anthropic.claude-opus-5-5'], agentic_connector_ids=['wsacn-github'], agentic_context_ids=['wsactx-a1b2c3d4'], workspace_enforced_policy_id='wsep-a1b2c3d4', agent_enforced_policy_id='wsae-a1b2c3d4', tags=[{'Key': 'team', 'Value': 'platform'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.create_agentic_persona_configuration_request.CreateAgenticPersonaConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.create_agentic_persona_configuration_result.CreateAgenticPersonaConfigurationResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.create_agentic_persona_configuration

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.create_agentic_persona_configuration.async_create_agentic_persona_configuration(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_agentic_persona_configuration

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_agentic_persona_configuration.async_create_agentic_persona_configuration(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAgenticPersonaConfiguration")
        )
        input_: capo_workspaces.types.create_agentic_persona_configuration_request.CreateAgenticPersonaConfigurationRequest = {
            "name": name,
            "model_ids": model_ids,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if agentic_connector_ids is not None:
            input_["agentic_connector_ids"] = agentic_connector_ids
        if agentic_context_ids is not None:
            input_["agentic_context_ids"] = agentic_context_ids
        if workspace_enforced_policy_id is not None:
            input_["workspace_enforced_policy_id"] = workspace_enforced_policy_id
        if agent_enforced_policy_id is not None:
            input_["agent_enforced_policy_id"] = agent_enforced_policy_id
        if agentic_management_mode is not None:
            input_["agentic_management_mode"] = agentic_management_mode
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_connect_client_add_in(
        self,
        *,
        resource_id: "capo_workspaces.types.directory_id.DirectoryId",
        name: "capo_workspaces.types.add_in_name.AddInName",
        url: "capo_workspaces.types.add_in_url.AddInUrl",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.create_connect_client_add_in_result.CreateConnectClientAddInResult":
        """<p>Creates a client-add-in for Connect Customer within a directory. You can create only one Connect Customer client add-in within a directory.</p> <p>This client add-in allows WorkSpaces users to seamlessly connect to Connect Customer.</p>

        Args:
            resource_id (str): <p>The directory identifier for which to configure the client add-in.</p>
            name (str): <p>The name of the client add-in.</p>
            url (str): <p>The endpoint URL of the Connect Customer client add-in.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_workspaces.errors.resource_creation_failed_exception.ResourceCreationFailedException: <p>The resource could not be created.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.create_connect_client_add_in_request.CreateConnectClientAddInRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.create_connect_client_add_in_result.CreateConnectClientAddInResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.create_connect_client_add_in

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.create_connect_client_add_in.async_create_connect_client_add_in(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_connect_client_add_in

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_connect_client_add_in.async_create_connect_client_add_in(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateConnectClientAddIn")
        )
        input_: capo_workspaces.types.create_connect_client_add_in_request.CreateConnectClientAddInRequest = {
            "resource_id": resource_id,
            "name": name,
            "url": url,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_connection_alias(
        self,
        *,
        connection_string: "capo_workspaces.types.connection_string.ConnectionString",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        tags: Optional["capo_workspaces.types.tag_list.TagList"] = None,
    ) -> "capo_workspaces.types.create_connection_alias_result.CreateConnectionAliasResult":
        """<p>Creates the specified connection alias for use with cross-Region redirection. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/cross-region-redirection.html"> Cross-Region Redirection for Amazon WorkSpaces</a>.</p>

        Args:
            connection_string (str): <p>A connection string in the form of a fully qualified domain name (FQDN), such as <code>www.example.com</code>.</p> <important> <p>After you create a connection string, it is always associated to your Amazon Web Services account. You cannot recreate the same connection string with a different account, even if you delete all instances of it from the original account. The connection string is globally reserved for your account.</p> </important>
            tags (list[capo_workspaces.types.tag.Tag], optional): <p>The tags to associate with the connection alias.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.create_connection_alias_request.CreateConnectionAliasRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.create_connection_alias_result.CreateConnectionAliasResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.create_connection_alias

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.create_connection_alias.async_create_connection_alias(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_connection_alias

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_connection_alias.async_create_connection_alias(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateConnectionAlias")
        )
        input_: capo_workspaces.types.create_connection_alias_request.CreateConnectionAliasRequest = {
            "connection_string": connection_string
        }
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_ip_group(
        self,
        *,
        group_name: "capo_workspaces.types.ip_group_name.IpGroupName",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        group_desc: Optional["capo_workspaces.types.ip_group_desc.IpGroupDesc"] = None,
        user_rules: Optional["capo_workspaces.types.ip_rule_list.IpRuleList"] = None,
        tags: Optional["capo_workspaces.types.tag_list.TagList"] = None,
    ) -> "capo_workspaces.types.create_ip_group_result.CreateIpGroupResult":
        """<p>Creates an IP access control group.</p> <p>An IP access control group provides you with the ability to control the IP addresses from which users are allowed to access their WorkSpaces. To specify the CIDR address ranges, add rules to your IP access control group and then associate the group with your directory. You can add rules when you create the group or at any time using <a>AuthorizeIpRules</a>.</p> <p>There is a default IP access control group associated with your directory. If you don't associate an IP access control group with your directory, the default group is used. The default group includes a default rule that allows users to access their WorkSpaces from anywhere. You cannot modify the default IP access control group for your directory.</p>

        Args:
            group_name (str): <p>The name of the group.</p>
            group_desc (str, optional): <p>The description of the group.</p>
            user_rules (list[capo_workspaces.types.ip_rule_item.IpRuleItem], optional): <p>The rules to add to the group.</p>
            tags (list[capo_workspaces.types.tag.Tag], optional): <p>The tags. Each WorkSpaces resource can have a maximum of 50 tags.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_workspaces.errors.resource_creation_failed_exception.ResourceCreationFailedException: <p>The resource could not be created.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.create_ip_group_request.CreateIpGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.create_ip_group_result.CreateIpGroupResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.create_ip_group

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.create_ip_group.async_create_ip_group(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_ip_group

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_ip_group.async_create_ip_group(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateIpGroup")
        )
        input_: capo_workspaces.types.create_ip_group_request.CreateIpGroupRequest = {
            "group_name": group_name
        }
        if group_desc is not None:
            input_["group_desc"] = group_desc
        if user_rules is not None:
            input_["user_rules"] = user_rules
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_standby_workspaces(
        self,
        *,
        primary_region: "capo_workspaces.types.region.Region",
        standby_workspaces: "capo_workspaces.types.standby_workspaces_list.StandbyWorkspacesList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.create_standby_workspaces_result.CreateStandbyWorkspacesResult":
        """<p>Creates a standby WorkSpace in a secondary Region.</p>

        Args:
            primary_region (str): <p>The Region of the primary WorkSpace.</p>
            standby_workspaces (list[capo_workspaces.types.standby_workspace.StandbyWorkspace]): <p>Information about the standby WorkSpace to be created.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.create_standby_workspaces_request.CreateStandbyWorkspacesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.create_standby_workspaces_result.CreateStandbyWorkspacesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.create_standby_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.create_standby_workspaces.async_create_standby_workspaces(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_standby_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_standby_workspaces.async_create_standby_workspaces(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateStandbyWorkspaces")
        )
        input_: capo_workspaces.types.create_standby_workspaces_request.CreateStandbyWorkspacesRequest = {
            "primary_region": primary_region,
            "standby_workspaces": standby_workspaces,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_tags(
        self,
        *,
        resource_id: "capo_workspaces.types.non_empty_string.NonEmptyString",
        tags: "capo_workspaces.types.tag_list.TagList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.create_tags_result.CreateTagsResult":
        """<p>Creates the specified tags for the specified WorkSpaces resource.</p>

        Args:
            resource_id (str): <p>The identifier of the WorkSpaces resource. The supported resource types are WorkSpaces, registered directories, images, custom bundles, IP access control groups, connection aliases, agentic persona configurations, agentic contexts (Markdown content files for agents), WorkSpace-enforced policies, and agent-enforced policies.</p>
            tags (list[capo_workspaces.types.tag.Tag]): <p>The tags. Each WorkSpaces resource can have a maximum of 50 tags.</p>

        Raises:
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.create_tags_request.CreateTagsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.create_tags_result.CreateTagsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.create_tags

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.create_tags.async_create_tags(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_tags

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_tags.async_create_tags(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateTags")
        )
        input_: capo_workspaces.types.create_tags_request.CreateTagsRequest = {
            "resource_id": resource_id,
            "tags": tags,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_updated_workspace_image(
        self,
        *,
        name: "capo_workspaces.types.workspace_image_name.WorkspaceImageName",
        description: "capo_workspaces.types.workspace_image_description.WorkspaceImageDescription",
        source_image_id: "capo_workspaces.types.workspace_image_id.WorkspaceImageId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        tags: Optional["capo_workspaces.types.tag_list.TagList"] = None,
    ) -> "capo_workspaces.types.create_updated_workspace_image_result.CreateUpdatedWorkspaceImageResult":
        """<p>Creates a new updated WorkSpace image based on the specified source image. The new updated WorkSpace image has the latest drivers and other updates required by the Amazon WorkSpaces components.</p> <p>To determine which WorkSpace images need to be updated with the latest Amazon WorkSpaces requirements, use <a href="https://docs.aws.amazon.com/workspaces/latest/api/API_DescribeWorkspaceImages.html"> DescribeWorkspaceImages</a>.</p> <note> <ul> <li> <p>Only Windows 10, Windows Server 2016, and Windows Server 2019 WorkSpace images can be programmatically updated at this time.</p> </li> <li> <p>Microsoft Windows updates and other application updates are not included in the update process.</p> </li> <li> <p>The source WorkSpace image is not deleted. You can delete the source image after you've verified your new updated image and created a new bundle. </p> </li> </ul> </note>

        Args:
            name (str): <p>The name of the new updated WorkSpace image.</p>
            description (str): <p>A description of whether updates for the WorkSpace image are available.</p>
            source_image_id (str): <p>The identifier of the source WorkSpace image.</p>
            tags (list[capo_workspaces.types.tag.Tag], optional): <p>The tags that you want to add to the new updated WorkSpace image.</p> <note> <p>To add tags at the same time when you're creating the updated image, you must create an IAM policy that grants your IAM user permissions to use <code>workspaces:CreateTags</code>. </p> </note>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.create_updated_workspace_image_request.CreateUpdatedWorkspaceImageRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.create_updated_workspace_image_result.CreateUpdatedWorkspaceImageResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.create_updated_workspace_image

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.create_updated_workspace_image.async_create_updated_workspace_image(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_updated_workspace_image

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_updated_workspace_image.async_create_updated_workspace_image(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateUpdatedWorkspaceImage")
        )
        input_: capo_workspaces.types.create_updated_workspace_image_request.CreateUpdatedWorkspaceImageRequest = {
            "name": name,
            "description": description,
            "source_image_id": source_image_id,
        }
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_workspace_bundle(
        self,
        *,
        bundle_name: "capo_workspaces.types.workspace_bundle_name.WorkspaceBundleName",
        bundle_description: "capo_workspaces.types.workspace_bundle_description.WorkspaceBundleDescription",
        image_id: "capo_workspaces.types.workspace_image_id.WorkspaceImageId",
        compute_type: "capo_workspaces.types.compute_type.ComputeType",
        user_storage: "capo_workspaces.types.user_storage.UserStorage",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        root_storage: Optional["capo_workspaces.types.root_storage.RootStorage"] = None,
        tags: Optional["capo_workspaces.types.tag_list.TagList"] = None,
    ) -> "capo_workspaces.types.create_workspace_bundle_result.CreateWorkspaceBundleResult":
        """<p>Creates the specified WorkSpace bundle. For more information about creating WorkSpace bundles, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/create-custom-bundle.html"> Create a Custom WorkSpaces Image and Bundle</a>.</p>

        Args:
            bundle_name (str): <p>The name of the bundle.</p>
            bundle_description (str): <p>The description of the bundle.</p>
            image_id (str): <p>The identifier of the image that is used to create the bundle.</p>
            tags (list[capo_workspaces.types.tag.Tag], optional): <p>The tags associated with the bundle.</p> <note> <p>To add tags at the same time when you're creating the bundle, you must create an IAM policy that grants your IAM user permissions to use <code>workspaces:CreateTags</code>. </p> </note>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.resource_unavailable_exception.ResourceUnavailableException: <p>The specified resource is not available.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.create_workspace_bundle_request.CreateWorkspaceBundleRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.create_workspace_bundle_result.CreateWorkspaceBundleResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.create_workspace_bundle

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.create_workspace_bundle.async_create_workspace_bundle(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_workspace_bundle

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_workspace_bundle.async_create_workspace_bundle(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateWorkspaceBundle")
        )
        input_: capo_workspaces.types.create_workspace_bundle_request.CreateWorkspaceBundleRequest = {
            "bundle_name": bundle_name,
            "bundle_description": bundle_description,
            "image_id": image_id,
            "compute_type": compute_type,
            "user_storage": user_storage,
        }
        if root_storage is not None:
            input_["root_storage"] = root_storage
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_workspace_enforced_policy(
        self,
        *,
        name: "capo_workspaces.types.enforced_policy_name.EnforcedPolicyName",
        policy_body: "capo_workspaces.types.enforced_policy_body.EnforcedPolicyBody",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        client_token: Optional[
            "capo_workspaces.types.idempotency_token.IdempotencyToken"
        ] = None,
        tags: Optional["capo_workspaces.types.tag_list.TagList"] = None,
    ) -> "capo_workspaces.types.create_workspace_enforced_policy_result.CreateWorkspaceEnforcedPolicyResult":
        """<p>Creates a WorkSpace-enforced policy, which the WorkSpace applies. The name must be unique among the WorkSpace-enforced policies in your account. If it isn't, the operation returns <code>ConflictException</code>, and its <code>ResourceId</code> identifies the existing policy. If your account would exceed its maximum number of WorkSpace-enforced policies, the operation returns <code>ServiceQuotaExceededException</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request with the same parameters, the service returns the result of that request and doesn't create another WorkSpace-enforced policy.</p> <p>If you reuse the token with different parameters, the operation returns <code>ValidationException</code>. If you deleted the policy created with this token, the operation returns <code>ConflictException</code>.</p>
            name (str): <p>The name of the WorkSpace-enforced policy.</p>
            policy_body (str): <p>Specifies the policy document, in JSON format, that defines the enforced policy. It can be up to 65,536 characters long and can't contain control characters other than tab, line feed, and carriage return.</p>
            tags (list[capo_workspaces.types.tag.Tag], optional): <p>The tags to add to the WorkSpace-enforced policy. Each tag key can appear only once.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce the number of resources in your request.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Creating a WorkSpace-enforced policy
            The following example creates a WorkSpace-enforced policy that keeps internet access on.

            >>> await client.create_workspace_enforced_policy(client_token='a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', name='default-network', policy_body='{"disableInternetAccess":false,"deniedPaths":[]}')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.create_workspace_enforced_policy_request.CreateWorkspaceEnforcedPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.create_workspace_enforced_policy_result.CreateWorkspaceEnforcedPolicyResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.create_workspace_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.create_workspace_enforced_policy.async_create_workspace_enforced_policy(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_workspace_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_workspace_enforced_policy.async_create_workspace_enforced_policy(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_workspaces.types.create_workspace_enforced_policy_request.CreateWorkspaceEnforcedPolicyRequest",
        ) -> dict[str, Any]:
            import capo_workspaces.types.create_workspace_enforced_policy_request

            return capo_workspaces.types.create_workspace_enforced_policy_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateWorkspaceEnforcedPolicy", redact_input=_redact_input
            ),
        )
        input_: capo_workspaces.types.create_workspace_enforced_policy_request.CreateWorkspaceEnforcedPolicyRequest = {
            "name": name,
            "policy_body": policy_body,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_workspace_image(
        self,
        *,
        name: "capo_workspaces.types.workspace_image_name.WorkspaceImageName",
        description: "capo_workspaces.types.workspace_image_description.WorkspaceImageDescription",
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        tags: Optional["capo_workspaces.types.tag_list.TagList"] = None,
    ) -> (
        "capo_workspaces.types.create_workspace_image_result.CreateWorkspaceImageResult"
    ):
        """<p>Creates a new WorkSpace image from an existing WorkSpace.</p>

        Args:
            name (str): <p>The name of the new WorkSpace image.</p>
            description (str): <p>The description of the new WorkSpace image.</p>
            workspace_id (str): <p>The identifier of the source WorkSpace</p>
            tags (list[capo_workspaces.types.tag.Tag], optional): <p>The tags that you want to add to the new WorkSpace image. To add tags when you're creating the image, you must create an IAM policy that grants your IAM user permission to use <code>workspaces:CreateTags</code>.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.create_workspace_image_request.CreateWorkspaceImageRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.create_workspace_image_result.CreateWorkspaceImageResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.create_workspace_image

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.create_workspace_image.async_create_workspace_image(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_workspace_image

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_workspace_image.async_create_workspace_image(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateWorkspaceImage")
        )
        input_: capo_workspaces.types.create_workspace_image_request.CreateWorkspaceImageRequest = {
            "name": name,
            "description": description,
            "workspace_id": workspace_id,
        }
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_workspaces(
        self,
        *,
        workspaces: "capo_workspaces.types.workspace_request_list.WorkspaceRequestList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.create_workspaces_result.CreateWorkspacesResult":
        """<p>Creates one or more WorkSpaces.</p> <p>This operation is asynchronous and returns before the WorkSpaces are created.</p> <note> <ul> <li> <p>The <code>MANUAL</code> running mode value is only supported by Amazon WorkSpaces Core. Contact your account team to be allow-listed to use this value. For more information, see <a href="http://aws.amazon.com/workspaces/core/">Amazon WorkSpaces Core</a>.</p> </li> <li> <p>You don't need to specify the <code>PCOIP</code> protocol for Linux bundles because DCV (formerly WSP) is the default protocol for those bundles.</p> </li> <li> <p>User-decoupled WorkSpaces are only supported by Amazon WorkSpaces Core.</p> </li> <li> <p>Review your running mode to ensure you are using one that is optimal for your needs and budget. For more information on switching running modes, see <a href="http://aws.amazon.com/workspaces-family/workspaces/faqs/#:~:text=Can%20I%20switch%20between%20hourly%20and%20monthly%20billing%20on%20WorkSpaces%20Personal%3F"> Can I switch between hourly and monthly billing?</a> </p> </li> </ul> </note>

        Args:
            workspaces (list[capo_workspaces.types.workspace_request.WorkspaceRequest]): <p>The WorkSpaces to create. You can specify up to 25 WorkSpaces.</p>

        Raises:
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.create_workspaces_request.CreateWorkspacesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.create_workspaces_result.CreateWorkspacesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.create_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.create_workspaces.async_create_workspaces(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_workspaces.async_create_workspaces(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateWorkspaces")
        )
        input_: capo_workspaces.types.create_workspaces_request.CreateWorkspacesRequest = {
            "workspaces": workspaces
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_workspaces_pool(
        self,
        *,
        pool_name: "capo_workspaces.types.workspaces_pool_name.WorkspacesPoolName",
        description: "capo_workspaces.types.update_description.UpdateDescription",
        bundle_id: "capo_workspaces.types.bundle_id.BundleId",
        directory_id: "capo_workspaces.types.directory_id.DirectoryId",
        capacity: "capo_workspaces.types.capacity.Capacity",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        tags: Optional["capo_workspaces.types.tag_list.TagList"] = None,
        application_settings: Optional[
            "capo_workspaces.types.application_settings_request.ApplicationSettingsRequest"
        ] = None,
        timeout_settings: Optional[
            "capo_workspaces.types.timeout_settings.TimeoutSettings"
        ] = None,
        running_mode: Optional[
            "capo_workspaces.types.pools_running_mode.PoolsRunningMode"
        ] = None,
    ) -> (
        "capo_workspaces.types.create_workspaces_pool_result.CreateWorkspacesPoolResult"
    ):
        """<note> <p>End of support notice: On December 31, 2027, Amazon Web Services will end support for Amazon WorkSpaces Pools. After December 31, 2027, you will no longer be able to access the Amazon WorkSpaces Pools console or Amazon WorkSpaces Pools resources. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/wsp-pools-end-of-support.html">Amazon WorkSpaces Pools end of support</a>. </p> </note> <p>Creates a pool of WorkSpaces.</p>

        Args:
            pool_name (str): <p>The name of the pool.</p>
            description (str): <p>The pool description.</p>
            bundle_id (str): <p>The identifier of the bundle for the pool.</p>
            directory_id (str): <p>The identifier of the directory for the pool.</p>
            capacity (capo_workspaces.types.capacity.Capacity): <p>The user capacity of the pool.</p>
            tags (list[capo_workspaces.types.tag.Tag], optional): <p>The tags for the pool.</p>
            application_settings (capo_workspaces.types.application_settings_request.ApplicationSettingsRequest, optional): <p>Indicates the application settings of the pool.</p>
            timeout_settings (capo_workspaces.types.timeout_settings.TimeoutSettings, optional): <p>Indicates the timeout settings of the pool.</p>
            running_mode (capo_workspaces.types.pools_running_mode.PoolsRunningMode, optional): <p>The running mode for the pool.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.create_workspaces_pool_request.CreateWorkspacesPoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.create_workspaces_pool_result.CreateWorkspacesPoolResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.create_workspaces_pool

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.create_workspaces_pool.async_create_workspaces_pool(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_workspaces_pool

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.create_workspaces_pool.async_create_workspaces_pool(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateWorkspacesPool")
        )
        input_: capo_workspaces.types.create_workspaces_pool_request.CreateWorkspacesPoolRequest = {
            "pool_name": pool_name,
            "description": description,
            "bundle_id": bundle_id,
            "directory_id": directory_id,
            "capacity": capacity,
        }
        if tags is not None:
            input_["tags"] = tags
        if application_settings is not None:
            input_["application_settings"] = application_settings
        if timeout_settings is not None:
            input_["timeout_settings"] = timeout_settings
        if running_mode is not None:
            input_["running_mode"] = running_mode

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_account_link_invitation(
        self,
        *,
        link_id: "capo_workspaces.types.link_id.LinkId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        client_token: Optional["capo_workspaces.types.client_token.ClientToken"] = None,
    ) -> "capo_workspaces.types.delete_account_link_invitation_result.DeleteAccountLinkInvitationResult":
        """<p>Deletes the account link invitation.</p>

        Args:
            link_id (str): <p>The identifier of the account link.</p>
            client_token (str, optional): <p>A string of up to 64 ASCII characters that Amazon WorkSpaces uses to ensure idempotent creation.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.internal_server_exception.InternalServerException: <p>An unexpected server error occurred. Retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.delete_account_link_invitation_request.DeleteAccountLinkInvitationRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.delete_account_link_invitation_result.DeleteAccountLinkInvitationResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.delete_account_link_invitation

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.delete_account_link_invitation.async_delete_account_link_invitation(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_account_link_invitation

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_account_link_invitation.async_delete_account_link_invitation(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAccountLinkInvitation")
        )
        input_: capo_workspaces.types.delete_account_link_invitation_request.DeleteAccountLinkInvitationRequest = {
            "link_id": link_id
        }
        if client_token is not None:
            input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_agent_enforced_policy(
        self,
        *,
        policy_id: "capo_workspaces.types.agent_enforced_policy_id.AgentEnforcedPolicyId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.delete_agent_enforced_policy_result.DeleteAgentEnforcedPolicyResult":
        """<p>Deletes an agent-enforced policy that you created. You can't undo this action. You can't delete a policy that Amazon owns. If you try, the operation returns <code>ValidationException</code>. You can't delete a policy that a persona configuration or a WorkSpace uses. If you try, the operation returns <code>ConflictException</code>, and its <code>ResourceId</code> identifies a persona configuration or WorkSpace that uses the policy.</p>

        Args:
            policy_id (str): <p>The identifier of the policy.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Deleting an agent-enforced policy
            The following example deletes an agent-enforced policy.

            >>> await client.delete_agent_enforced_policy(policy_id='wsae-a1b2c3d4')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.delete_agent_enforced_policy_request.DeleteAgentEnforcedPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.delete_agent_enforced_policy_result.DeleteAgentEnforcedPolicyResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.delete_agent_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.delete_agent_enforced_policy.async_delete_agent_enforced_policy(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_agent_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_agent_enforced_policy.async_delete_agent_enforced_policy(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAgentEnforcedPolicy")
        )
        input_: capo_workspaces.types.delete_agent_enforced_policy_request.DeleteAgentEnforcedPolicyRequest = {
            "policy_id": policy_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_agentic_context(
        self,
        *,
        agentic_context_id: "capo_workspaces.types.agentic_context_id.AgenticContextId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> (
        "capo_workspaces.types.delete_agentic_context_result.DeleteAgenticContextResult"
    ):
        """<p>Deletes an agentic context. You can't undo this action. You can't delete a context that a persona configuration or WorkSpace uses. If you try, the operation returns <code>ConflictException</code>, and its <code>ResourceId</code> identifies a persona configuration or WorkSpace that uses the context.</p>

        Args:
            agentic_context_id (str): <p>The identifier of the context.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Deleting a context
            The following example deletes a context.

            >>> await client.delete_agentic_context(agentic_context_id='wsactx-e5f6g7h8')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.delete_agentic_context_request.DeleteAgenticContextRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.delete_agentic_context_result.DeleteAgenticContextResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.delete_agentic_context

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.delete_agentic_context.async_delete_agentic_context(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_agentic_context

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_agentic_context.async_delete_agentic_context(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAgenticContext")
        )
        input_: capo_workspaces.types.delete_agentic_context_request.DeleteAgenticContextRequest = {
            "agentic_context_id": agentic_context_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_agentic_persona_configuration(
        self,
        *,
        agentic_persona_configuration_id: "capo_workspaces.types.agentic_persona_configuration_id.AgenticPersonaConfigurationId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.delete_agentic_persona_configuration_result.DeleteAgenticPersonaConfigurationResult":
        """<p>Deletes an agentic persona configuration. You can't undo this action. Deleting a persona configuration doesn't affect WorkSpaces that you already created with it. If another request is already deleting the persona configuration, the operation returns <code>ConflictException</code>.</p>

        Args:
            agentic_persona_configuration_id (str): <p>The identifier of the persona configuration.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Deleting a persona configuration
            The following example deletes a persona configuration.

            >>> await client.delete_agentic_persona_configuration(agentic_persona_configuration_id='wsapc-a1b2c3d4')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.delete_agentic_persona_configuration_request.DeleteAgenticPersonaConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.delete_agentic_persona_configuration_result.DeleteAgenticPersonaConfigurationResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.delete_agentic_persona_configuration

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.delete_agentic_persona_configuration.async_delete_agentic_persona_configuration(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_agentic_persona_configuration

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_agentic_persona_configuration.async_delete_agentic_persona_configuration(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAgenticPersonaConfiguration")
        )
        input_: capo_workspaces.types.delete_agentic_persona_configuration_request.DeleteAgenticPersonaConfigurationRequest = {
            "agentic_persona_configuration_id": agentic_persona_configuration_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_client_branding(
        self,
        *,
        resource_id: "capo_workspaces.types.directory_id.DirectoryId",
        platforms: "capo_workspaces.types.client_device_type_list.ClientDeviceTypeList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> (
        "capo_workspaces.types.delete_client_branding_result.DeleteClientBrandingResult"
    ):
        """<p>Deletes customized client branding. Client branding allows you to customize your WorkSpace's client login portal. You can tailor your login portal company logo, the support email address, support link, link to reset password, and a custom message for users trying to sign in.</p> <p>After you delete your customized client branding, your login portal reverts to the default client branding.</p>

        Args:
            resource_id (str): <p>The directory identifier of the WorkSpace for which you want to delete client branding.</p>
            platforms (list[capo_workspaces.types.client_device_type.ClientDeviceType]): <p>The device type for which you want to delete client branding.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.delete_client_branding_request.DeleteClientBrandingRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.delete_client_branding_result.DeleteClientBrandingResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.delete_client_branding

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.delete_client_branding.async_delete_client_branding(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_client_branding

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_client_branding.async_delete_client_branding(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteClientBranding")
        )
        input_: capo_workspaces.types.delete_client_branding_request.DeleteClientBrandingRequest = {
            "resource_id": resource_id,
            "platforms": platforms,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_connect_client_add_in(
        self,
        *,
        add_in_id: "capo_workspaces.types.amazon_uuid.AmazonUuid",
        resource_id: "capo_workspaces.types.directory_id.DirectoryId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.delete_connect_client_add_in_result.DeleteConnectClientAddInResult":
        """<p>Deletes a client-add-in for Connect Customer that is configured within a directory.</p>

        Args:
            add_in_id (str): <p>The identifier of the client add-in to delete.</p>
            resource_id (str): <p>The directory identifier for which the client add-in is configured.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.delete_connect_client_add_in_request.DeleteConnectClientAddInRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.delete_connect_client_add_in_result.DeleteConnectClientAddInResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.delete_connect_client_add_in

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.delete_connect_client_add_in.async_delete_connect_client_add_in(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_connect_client_add_in

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_connect_client_add_in.async_delete_connect_client_add_in(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteConnectClientAddIn")
        )
        input_: capo_workspaces.types.delete_connect_client_add_in_request.DeleteConnectClientAddInRequest = {
            "add_in_id": add_in_id,
            "resource_id": resource_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_connection_alias(
        self,
        *,
        alias_id: "capo_workspaces.types.connection_alias_id.ConnectionAliasId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.delete_connection_alias_result.DeleteConnectionAliasResult":
        """<p>Deletes the specified connection alias. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/cross-region-redirection.html"> Cross-Region Redirection for Amazon WorkSpaces</a>.</p> <important> <p> <b>If you will no longer be using a fully qualified domain name (FQDN) as the registration code for your WorkSpaces users, you must take certain precautions to prevent potential security issues.</b> For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/cross-region-redirection.html#cross-region-redirection-security-considerations"> Security Considerations if You Stop Using Cross-Region Redirection</a>.</p> </important> <note> <p>To delete a connection alias that has been shared, the shared account must first disassociate the connection alias from any directories it has been associated with. Then you must unshare the connection alias from the account it has been shared with. You can delete a connection alias only after it is no longer shared with any accounts or associated with any directories.</p> </note>

        Args:
            alias_id (str): <p>The identifier of the connection alias to delete.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_associated_exception.ResourceAssociatedException: <p>The resource is associated with a directory.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.delete_connection_alias_request.DeleteConnectionAliasRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.delete_connection_alias_result.DeleteConnectionAliasResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.delete_connection_alias

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.delete_connection_alias.async_delete_connection_alias(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_connection_alias

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_connection_alias.async_delete_connection_alias(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteConnectionAlias")
        )
        input_: capo_workspaces.types.delete_connection_alias_request.DeleteConnectionAliasRequest = {
            "alias_id": alias_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_ip_group(
        self,
        *,
        group_id: "capo_workspaces.types.ip_group_id.IpGroupId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.delete_ip_group_result.DeleteIpGroupResult":
        """<p>Deletes the specified IP access control group.</p> <p>You cannot delete an IP access control group that is associated with a directory.</p>

        Args:
            group_id (str): <p>The identifier of the IP access control group.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_associated_exception.ResourceAssociatedException: <p>The resource is associated with a directory.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.delete_ip_group_request.DeleteIpGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.delete_ip_group_result.DeleteIpGroupResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.delete_ip_group

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.delete_ip_group.async_delete_ip_group(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_ip_group

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_ip_group.async_delete_ip_group(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteIpGroup")
        )
        input_: capo_workspaces.types.delete_ip_group_request.DeleteIpGroupRequest = {
            "group_id": group_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_tags(
        self,
        *,
        resource_id: "capo_workspaces.types.non_empty_string.NonEmptyString",
        tag_keys: "capo_workspaces.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.delete_tags_result.DeleteTagsResult":
        """<p>Deletes the specified tags from the specified WorkSpaces resource.</p>

        Args:
            resource_id (str): <p>The identifier of the WorkSpaces resource. The supported resource types are WorkSpaces, registered directories, images, custom bundles, IP access control groups, connection aliases, agentic persona configurations, agentic contexts (Markdown content files for agents), WorkSpace-enforced policies, and agent-enforced policies.</p>
            tag_keys (list[str]): <p>The tag keys.</p>

        Raises:
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.delete_tags_request.DeleteTagsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.delete_tags_result.DeleteTagsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.delete_tags

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.delete_tags.async_delete_tags(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_tags

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_tags.async_delete_tags(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTags")
        )
        input_: capo_workspaces.types.delete_tags_request.DeleteTagsRequest = {
            "resource_id": resource_id,
            "tag_keys": tag_keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_workspace_bundle(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        bundle_id: Optional["capo_workspaces.types.bundle_id.BundleId"] = None,
    ) -> "capo_workspaces.types.delete_workspace_bundle_result.DeleteWorkspaceBundleResult":
        """<p>Deletes the specified WorkSpace bundle. For more information about deleting WorkSpace bundles, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/delete_bundle.html"> Delete a Custom WorkSpaces Bundle or Image</a>.</p>

        Args:
            bundle_id (str, optional): <p>The identifier of the bundle.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_associated_exception.ResourceAssociatedException: <p>The resource is associated with a directory.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.delete_workspace_bundle_request.DeleteWorkspaceBundleRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.delete_workspace_bundle_result.DeleteWorkspaceBundleResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.delete_workspace_bundle

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.delete_workspace_bundle.async_delete_workspace_bundle(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_workspace_bundle

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_workspace_bundle.async_delete_workspace_bundle(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteWorkspaceBundle")
        )
        input_: capo_workspaces.types.delete_workspace_bundle_request.DeleteWorkspaceBundleRequest = {}
        if bundle_id is not None:
            input_["bundle_id"] = bundle_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_workspace_enforced_policy(
        self,
        *,
        policy_id: "capo_workspaces.types.workspace_enforced_policy_id.WorkspaceEnforcedPolicyId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.delete_workspace_enforced_policy_result.DeleteWorkspaceEnforcedPolicyResult":
        """<p>Deletes a WorkSpace-enforced policy that you created. You can't undo this action. You can't delete a policy that Amazon owns. If you try, the operation returns <code>ValidationException</code>. You can't delete a policy that a persona configuration or a WorkSpace uses. If you try, the operation returns <code>ConflictException</code>, and its <code>ResourceId</code> identifies a persona configuration or WorkSpace that uses the policy.</p>

        Args:
            policy_id (str): <p>The identifier of the policy.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Deleting a WorkSpace-enforced policy
            The following example deletes a WorkSpace-enforced policy.

            >>> await client.delete_workspace_enforced_policy(policy_id='wsep-a1b2c3d4')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.delete_workspace_enforced_policy_request.DeleteWorkspaceEnforcedPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.delete_workspace_enforced_policy_result.DeleteWorkspaceEnforcedPolicyResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.delete_workspace_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.delete_workspace_enforced_policy.async_delete_workspace_enforced_policy(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_workspace_enforced_policy

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_workspace_enforced_policy.async_delete_workspace_enforced_policy(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteWorkspaceEnforcedPolicy")
        )
        input_: capo_workspaces.types.delete_workspace_enforced_policy_request.DeleteWorkspaceEnforcedPolicyRequest = {
            "policy_id": policy_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_workspace_image(
        self,
        *,
        image_id: "capo_workspaces.types.workspace_image_id.WorkspaceImageId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> (
        "capo_workspaces.types.delete_workspace_image_result.DeleteWorkspaceImageResult"
    ):
        """<p>Deletes the specified image from your account. To delete an image, you must first delete any bundles that are associated with the image and unshare the image if it is shared with other accounts. </p>

        Args:
            image_id (str): <p>The identifier of the image.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.resource_associated_exception.ResourceAssociatedException: <p>The resource is associated with a directory.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.delete_workspace_image_request.DeleteWorkspaceImageRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.delete_workspace_image_result.DeleteWorkspaceImageResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.delete_workspace_image

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.delete_workspace_image.async_delete_workspace_image(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_workspace_image

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.delete_workspace_image.async_delete_workspace_image(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteWorkspaceImage")
        )
        input_: capo_workspaces.types.delete_workspace_image_request.DeleteWorkspaceImageRequest = {
            "image_id": image_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def deploy_workspace_applications(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        force: Optional["capo_workspaces.types.boolean_object.BooleanObject"] = None,
    ) -> "capo_workspaces.types.deploy_workspace_applications_result.DeployWorkspaceApplicationsResult":
        """<p>Deploys associated applications to the specified WorkSpace</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>
            force (bool, optional): <p>Indicates whether the force flag is applied for the specified WorkSpace. When the force flag is enabled, it allows previously failed deployments to be retried.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.incompatible_applications_exception.IncompatibleApplicationsException: <p>The specified application is not compatible with the resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_in_use_exception.ResourceInUseException: <p>The specified resource is currently in use.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.deploy_workspace_applications_request.DeployWorkspaceApplicationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.deploy_workspace_applications_result.DeployWorkspaceApplicationsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.deploy_workspace_applications

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.deploy_workspace_applications.async_deploy_workspace_applications(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.deploy_workspace_applications

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.deploy_workspace_applications.async_deploy_workspace_applications(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeployWorkspaceApplications")
        )
        input_: capo_workspaces.types.deploy_workspace_applications_request.DeployWorkspaceApplicationsRequest = {
            "workspace_id": workspace_id
        }
        if force is not None:
            input_["force"] = force

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def deregister_workspace_directory(
        self,
        *,
        directory_id: "capo_workspaces.types.directory_id.DirectoryId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.deregister_workspace_directory_result.DeregisterWorkspaceDirectoryResult":
        """<p>Deregisters the specified directory. This operation is asynchronous and returns before the WorkSpace directory is deregistered. If any WorkSpaces are registered to this directory, you must remove them before you can deregister the directory.</p> <note> <p>Simple AD and AD Connector are made available to you free of charge to use with WorkSpaces. If there are no WorkSpaces being used with your Simple AD or AD Connector directory for 30 consecutive days, this directory will be automatically deregistered for use with Amazon WorkSpaces, and you will be charged for this directory as per the <a href="http://aws.amazon.com/directoryservice/pricing/">Directory Service pricing terms</a>.</p> <p>To delete empty directories, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/delete-workspaces-directory.html"> Delete the Directory for Your WorkSpaces</a>. If you delete your Simple AD or AD Connector directory, you can always create a new one when you want to start using WorkSpaces again.</p> </note>

        Args:
            directory_id (str): <p>The identifier of the directory. If any WorkSpaces are registered to this directory, you must remove them before you deregister the directory, or you will receive an OperationNotSupportedException error.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.deregister_workspace_directory_request.DeregisterWorkspaceDirectoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.deregister_workspace_directory_result.DeregisterWorkspaceDirectoryResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.deregister_workspace_directory

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.deregister_workspace_directory.async_deregister_workspace_directory(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.deregister_workspace_directory

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.deregister_workspace_directory.async_deregister_workspace_directory(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeregisterWorkspaceDirectory")
        )
        input_: capo_workspaces.types.deregister_workspace_directory_request.DeregisterWorkspaceDirectoryRequest = {
            "directory_id": directory_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_account(
        self, *, config_overrides: Optional[AsyncWorkSpacesClientConfig] = None
    ) -> "capo_workspaces.types.describe_account_result.DescribeAccountResult":
        """<p>Retrieves a list that describes the configuration of Bring Your Own License (BYOL) for the specified account.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_account_request.DescribeAccountRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_account_result.DescribeAccountResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_account

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_account.async_describe_account(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_account

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_account.async_describe_account(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeAccount")
        )
        input_: capo_workspaces.types.describe_account_request.DescribeAccountRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_account_modifications(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_workspaces.types.describe_account_modifications_result.DescribeAccountModificationsResult":
        """<p>Retrieves a list that describes modifications to the configuration of Bring Your Own License (BYOL) for the specified account.</p>

        Args:
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_account_modifications_request.DescribeAccountModificationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_account_modifications_result.DescribeAccountModificationsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_account_modifications

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_account_modifications.async_describe_account_modifications(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_account_modifications

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_account_modifications.async_describe_account_modifications(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeAccountModifications")
        )
        input_: capo_workspaces.types.describe_account_modifications_request.DescribeAccountModificationsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_application_associations(
        self,
        *,
        application_id: "capo_workspaces.types.work_space_application_id.WorkSpaceApplicationId",
        associated_resource_types: "capo_workspaces.types.application_associated_resource_type_list.ApplicationAssociatedResourceTypeList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        max_results: Optional["capo_workspaces.types.limit.Limit"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_workspaces.types.describe_application_associations_result.DescribeApplicationAssociationsResult":
        """<p>Describes the associations between the application and the specified associated resources.</p>

        Args:
            max_results (int, optional): <p>The maximum number of associations to return.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>
            application_id (str): <p>The identifier of the specified application.</p>
            associated_resource_types (list[capo_workspaces.types.application_associated_resource_type.ApplicationAssociatedResourceType]): <p>The resource type of the associated resources.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_application_associations_request.DescribeApplicationAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_application_associations_result.DescribeApplicationAssociationsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_application_associations

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_application_associations.async_describe_application_associations(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_application_associations

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_application_associations.async_describe_application_associations(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeApplicationAssociations")
        )
        input_: capo_workspaces.types.describe_application_associations_request.DescribeApplicationAssociationsRequest = {
            "application_id": application_id,
            "associated_resource_types": associated_resource_types,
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

    async def iter_describe_application_associations(
        self,
        *,
        application_id: "capo_workspaces.types.work_space_application_id.WorkSpaceApplicationId",
        associated_resource_types: "capo_workspaces.types.application_associated_resource_type_list.ApplicationAssociatedResourceTypeList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        max_results: Optional["capo_workspaces.types.limit.Limit"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces.types.describe_application_associations_result.DescribeApplicationAssociationsResult]":
        _token = next_token
        while True:
            _response = await self.describe_application_associations(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                application_id=application_id,
                associated_resource_types=associated_resource_types,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_applications(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        application_ids: Optional[
            "capo_workspaces.types.work_space_application_id_list.WorkSpaceApplicationIdList"
        ] = None,
        compute_type_names: Optional[
            "capo_workspaces.types.compute_list.ComputeList"
        ] = None,
        license_type: Optional[
            "capo_workspaces.types.work_space_application_license_type.WorkSpaceApplicationLicenseType"
        ] = None,
        operating_system_names: Optional[
            "capo_workspaces.types.operating_system_name_list.OperatingSystemNameList"
        ] = None,
        owner: Optional[
            "capo_workspaces.types.work_space_application_owner.WorkSpaceApplicationOwner"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit.Limit"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> (
        "capo_workspaces.types.describe_applications_result.DescribeApplicationsResult"
    ):
        """<p>Describes the specified applications by filtering based on their compute types, license availability, operating systems, and owners.</p>

        Args:
            application_ids (list[str], optional): <p>The identifiers of one or more applications.</p>
            compute_type_names (list[capo_workspaces.types.compute.Compute], optional): <p>The compute types supported by the applications.</p>
            license_type (capo_workspaces.types.work_space_application_license_type.WorkSpaceApplicationLicenseType, optional): <p>The license availability for the applications.</p>
            operating_system_names (list[capo_workspaces.types.operating_system_name.OperatingSystemName], optional): <p>The operating systems supported by the applications.</p>
            owner (str, optional): <p>The owner of the applications.</p>
            max_results (int, optional): <p>The maximum number of applications to return.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_applications_request.DescribeApplicationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_applications_result.DescribeApplicationsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_applications

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_applications.async_describe_applications(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_applications

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_applications.async_describe_applications(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeApplications")
        )
        input_: capo_workspaces.types.describe_applications_request.DescribeApplicationsRequest = {}
        if application_ids is not None:
            input_["application_ids"] = application_ids
        if compute_type_names is not None:
            input_["compute_type_names"] = compute_type_names
        if license_type is not None:
            input_["license_type"] = license_type
        if operating_system_names is not None:
            input_["operating_system_names"] = operating_system_names
        if owner is not None:
            input_["owner"] = owner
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

    async def iter_describe_applications(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        application_ids: Optional[
            "capo_workspaces.types.work_space_application_id_list.WorkSpaceApplicationIdList"
        ] = None,
        compute_type_names: Optional[
            "capo_workspaces.types.compute_list.ComputeList"
        ] = None,
        license_type: Optional[
            "capo_workspaces.types.work_space_application_license_type.WorkSpaceApplicationLicenseType"
        ] = None,
        operating_system_names: Optional[
            "capo_workspaces.types.operating_system_name_list.OperatingSystemNameList"
        ] = None,
        owner: Optional[
            "capo_workspaces.types.work_space_application_owner.WorkSpaceApplicationOwner"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit.Limit"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces.types.describe_applications_result.DescribeApplicationsResult]":
        _token = next_token
        while True:
            _response = await self.describe_applications(
                config_overrides=config_overrides,
                application_ids=application_ids,
                compute_type_names=compute_type_names,
                license_type=license_type,
                operating_system_names=operating_system_names,
                owner=owner,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_bundle_associations(
        self,
        *,
        bundle_id: "capo_workspaces.types.bundle_id.BundleId",
        associated_resource_types: "capo_workspaces.types.bundle_associated_resource_type_list.BundleAssociatedResourceTypeList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.describe_bundle_associations_result.DescribeBundleAssociationsResult":
        """<p>Describes the associations between the applications and the specified bundle.</p>

        Args:
            bundle_id (str): <p>The identifier of the bundle.</p>
            associated_resource_types (list[capo_workspaces.types.bundle_associated_resource_type.BundleAssociatedResourceType]): <p>The resource types of the associated resource.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_bundle_associations_request.DescribeBundleAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_bundle_associations_result.DescribeBundleAssociationsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_bundle_associations

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_bundle_associations.async_describe_bundle_associations(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_bundle_associations

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_bundle_associations.async_describe_bundle_associations(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeBundleAssociations")
        )
        input_: capo_workspaces.types.describe_bundle_associations_request.DescribeBundleAssociationsRequest = {
            "bundle_id": bundle_id,
            "associated_resource_types": associated_resource_types,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_client_branding(
        self,
        *,
        resource_id: "capo_workspaces.types.directory_id.DirectoryId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.describe_client_branding_result.DescribeClientBrandingResult":
        """<p>Describes the specified client branding. Client branding allows you to customize the log in page of various device types for your users. You can add your company logo, the support email address, support link, link to reset password, and a custom message for users trying to sign in.</p> <note> <p>Only device types that have branding information configured will be shown in the response.</p> </note>

        Args:
            resource_id (str): <p>The directory identifier of the WorkSpace for which you want to view client branding information.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_client_branding_request.DescribeClientBrandingRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_client_branding_result.DescribeClientBrandingResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_client_branding

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_client_branding.async_describe_client_branding(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_client_branding

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_client_branding.async_describe_client_branding(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeClientBranding")
        )
        input_: capo_workspaces.types.describe_client_branding_request.DescribeClientBrandingRequest = {
            "resource_id": resource_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_client_properties(
        self,
        *,
        resource_ids: "capo_workspaces.types.resource_id_list.ResourceIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.describe_client_properties_result.DescribeClientPropertiesResult":
        """<p>Retrieves a list that describes one or more specified Amazon WorkSpaces clients.</p>

        Args:
            resource_ids (list[str]): <p>The resource identifier, in the form of directory IDs.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_client_properties_request.DescribeClientPropertiesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_client_properties_result.DescribeClientPropertiesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_client_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_client_properties.async_describe_client_properties(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_client_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_client_properties.async_describe_client_properties(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeClientProperties")
        )
        input_: capo_workspaces.types.describe_client_properties_request.DescribeClientPropertiesRequest = {
            "resource_ids": resource_ids
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_connect_client_add_ins(
        self,
        *,
        resource_id: "capo_workspaces.types.directory_id.DirectoryId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit.Limit"] = None,
    ) -> "capo_workspaces.types.describe_connect_client_add_ins_result.DescribeConnectClientAddInsResult":
        """<p>Retrieves a list of Connect Customer client add-ins that have been created.</p>

        Args:
            resource_id (str): <p>The directory identifier for which the client add-in is configured.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>
            max_results (int, optional): <p>The maximum number of items to return.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_connect_client_add_ins_request.DescribeConnectClientAddInsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_connect_client_add_ins_result.DescribeConnectClientAddInsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_connect_client_add_ins

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_connect_client_add_ins.async_describe_connect_client_add_ins(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_connect_client_add_ins

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_connect_client_add_ins.async_describe_connect_client_add_ins(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeConnectClientAddIns")
        )
        input_: capo_workspaces.types.describe_connect_client_add_ins_request.DescribeConnectClientAddInsRequest = {
            "resource_id": resource_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_connection_aliases(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        alias_ids: Optional[
            "capo_workspaces.types.connection_alias_id_list.ConnectionAliasIdList"
        ] = None,
        resource_id: Optional[
            "capo_workspaces.types.non_empty_string.NonEmptyString"
        ] = None,
        limit: Optional["capo_workspaces.types.limit.Limit"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_workspaces.types.describe_connection_aliases_result.DescribeConnectionAliasesResult":
        """<p>Retrieves a list that describes the connection aliases used for cross-Region redirection. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/cross-region-redirection.html"> Cross-Region Redirection for Amazon WorkSpaces</a>.</p>

        Args:
            alias_ids (list[str], optional): <p>The identifiers of the connection aliases to describe.</p>
            resource_id (str, optional): <p>The identifier of the directory associated with the connection alias.</p>
            limit (int, optional): <p>The maximum number of connection aliases to return.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results. </p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_connection_aliases_request.DescribeConnectionAliasesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_connection_aliases_result.DescribeConnectionAliasesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_connection_aliases

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_connection_aliases.async_describe_connection_aliases(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_connection_aliases

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_connection_aliases.async_describe_connection_aliases(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeConnectionAliases")
        )
        input_: capo_workspaces.types.describe_connection_aliases_request.DescribeConnectionAliasesRequest = {}
        if alias_ids is not None:
            input_["alias_ids"] = alias_ids
        if resource_id is not None:
            input_["resource_id"] = resource_id
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_connection_alias_permissions(
        self,
        *,
        alias_id: "capo_workspaces.types.connection_alias_id.ConnectionAliasId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit.Limit"] = None,
    ) -> "capo_workspaces.types.describe_connection_alias_permissions_result.DescribeConnectionAliasPermissionsResult":
        """<p>Describes the permissions that the owner of a connection alias has granted to another Amazon Web Services account for the specified connection alias. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/cross-region-redirection.html"> Cross-Region Redirection for Amazon WorkSpaces</a>.</p>

        Args:
            alias_id (str): <p>The identifier of the connection alias.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results. </p>
            max_results (int, optional): <p>The maximum number of results to return.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_connection_alias_permissions_request.DescribeConnectionAliasPermissionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_connection_alias_permissions_result.DescribeConnectionAliasPermissionsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_connection_alias_permissions

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_connection_alias_permissions.async_describe_connection_alias_permissions(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_connection_alias_permissions

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_connection_alias_permissions.async_describe_connection_alias_permissions(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeConnectionAliasPermissions")
        )
        input_: capo_workspaces.types.describe_connection_alias_permissions_request.DescribeConnectionAliasPermissionsRequest = {
            "alias_id": alias_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_custom_workspace_image_import(
        self,
        *,
        image_id: "capo_workspaces.types.workspace_image_id.WorkspaceImageId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.describe_custom_workspace_image_import_result.DescribeCustomWorkspaceImageImportResult":
        """<p>Retrieves information about a WorkSpace BYOL image being imported via ImportCustomWorkspaceImage.</p>

        Args:
            image_id (str): <p>The identifier of the WorkSpace image.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_custom_workspace_image_import_request.DescribeCustomWorkspaceImageImportRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_custom_workspace_image_import_result.DescribeCustomWorkspaceImageImportResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_custom_workspace_image_import

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_custom_workspace_image_import.async_describe_custom_workspace_image_import(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_custom_workspace_image_import

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_custom_workspace_image_import.async_describe_custom_workspace_image_import(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeCustomWorkspaceImageImport")
        )
        input_: capo_workspaces.types.describe_custom_workspace_image_import_request.DescribeCustomWorkspaceImageImportRequest = {
            "image_id": image_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_image_associations(
        self,
        *,
        image_id: "capo_workspaces.types.workspace_image_id.WorkspaceImageId",
        associated_resource_types: "capo_workspaces.types.image_associated_resource_type_list.ImageAssociatedResourceTypeList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.describe_image_associations_result.DescribeImageAssociationsResult":
        """<p>Describes the associations between the applications and the specified image.</p>

        Args:
            image_id (str): <p>The identifier of the image.</p>
            associated_resource_types (list[capo_workspaces.types.image_associated_resource_type.ImageAssociatedResourceType]): <p>The resource types of the associated resource.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_image_associations_request.DescribeImageAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_image_associations_result.DescribeImageAssociationsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_image_associations

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_image_associations.async_describe_image_associations(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_image_associations

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_image_associations.async_describe_image_associations(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeImageAssociations")
        )
        input_: capo_workspaces.types.describe_image_associations_request.DescribeImageAssociationsRequest = {
            "image_id": image_id,
            "associated_resource_types": associated_resource_types,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_ip_groups(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        group_ids: Optional[
            "capo_workspaces.types.ip_group_id_list.IpGroupIdList"
        ] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit.Limit"] = None,
    ) -> "capo_workspaces.types.describe_ip_groups_result.DescribeIpGroupsResult":
        """<p>Describes one or more of your IP access control groups.</p>

        Args:
            group_ids (list[str], optional): <p>The identifiers of one or more IP access control groups.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>
            max_results (int, optional): <p>The maximum number of items to return.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_ip_groups_request.DescribeIpGroupsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_ip_groups_result.DescribeIpGroupsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_ip_groups

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_ip_groups.async_describe_ip_groups(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_ip_groups

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_ip_groups.async_describe_ip_groups(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeIpGroups")
        )
        input_: capo_workspaces.types.describe_ip_groups_request.DescribeIpGroupsRequest = {}
        if group_ids is not None:
            input_["group_ids"] = group_ids
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_tags(
        self,
        *,
        resource_id: "capo_workspaces.types.non_empty_string.NonEmptyString",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.describe_tags_result.DescribeTagsResult":
        """<p>Describes the specified tags for the specified WorkSpaces resource.</p>

        Args:
            resource_id (str): <p>The identifier of the WorkSpaces resource. The supported resource types are WorkSpaces, registered directories, images, custom bundles, IP access control groups, connection aliases, agentic persona configurations, agentic contexts (Markdown content files for agents), WorkSpace-enforced policies, and agent-enforced policies.</p>

        Raises:
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_tags_request.DescribeTagsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_tags_result.DescribeTagsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_tags

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_tags.async_describe_tags(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_tags

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_tags.async_describe_tags(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeTags")
        )
        input_: capo_workspaces.types.describe_tags_request.DescribeTagsRequest = {
            "resource_id": resource_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_workspace_associations(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        associated_resource_types: "capo_workspaces.types.work_space_associated_resource_type_list.WorkSpaceAssociatedResourceTypeList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.describe_workspace_associations_result.DescribeWorkspaceAssociationsResult":
        """<p>Describes the associations betweens applications and the specified WorkSpace.</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>
            associated_resource_types (list[capo_workspaces.types.work_space_associated_resource_type.WorkSpaceAssociatedResourceType]): <p>The resource types of the associated resources.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_workspace_associations_request.DescribeWorkspaceAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_workspace_associations_result.DescribeWorkspaceAssociationsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspace_associations

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspace_associations.async_describe_workspace_associations(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspace_associations

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspace_associations.async_describe_workspace_associations(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeWorkspaceAssociations")
        )
        input_: capo_workspaces.types.describe_workspace_associations_request.DescribeWorkspaceAssociationsRequest = {
            "workspace_id": workspace_id,
            "associated_resource_types": associated_resource_types,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_workspace_bundles(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        bundle_ids: Optional[
            "capo_workspaces.types.bundle_id_list.BundleIdList"
        ] = None,
        owner: Optional["capo_workspaces.types.bundle_owner.BundleOwner"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_workspaces.types.describe_workspace_bundles_result.DescribeWorkspaceBundlesResult":
        """<p>Retrieves a list that describes the available WorkSpace bundles.</p> <p>You can filter the results using either bundle ID or owner, but not both.</p>

        Args:
            bundle_ids (list[str], optional): <p>The identifiers of the bundles. You cannot combine this parameter with any other filter.</p>
            owner (str, optional): <p>The owner of the bundles. You cannot combine this parameter with any other filter.</p> <p>To describe the bundles provided by Amazon Web Services, specify <code>AMAZON</code>. To describe the bundles that belong to your account, don't specify a value.</p>
            next_token (str, optional): <p>The token for the next set of results. (You received this token from a previous call.)</p>

        Raises:
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_workspace_bundles_request.DescribeWorkspaceBundlesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_workspace_bundles_result.DescribeWorkspaceBundlesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspace_bundles

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspace_bundles.async_describe_workspace_bundles(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspace_bundles

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspace_bundles.async_describe_workspace_bundles(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeWorkspaceBundles")
        )
        input_: capo_workspaces.types.describe_workspace_bundles_request.DescribeWorkspaceBundlesRequest = {}
        if bundle_ids is not None:
            input_["bundle_ids"] = bundle_ids
        if owner is not None:
            input_["owner"] = owner
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_describe_workspace_bundles(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        bundle_ids: Optional[
            "capo_workspaces.types.bundle_id_list.BundleIdList"
        ] = None,
        owner: Optional["capo_workspaces.types.bundle_owner.BundleOwner"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces.types.workspace_bundle.WorkspaceBundle]":
        _token = next_token
        while True:
            _response = await self.describe_workspace_bundles(
                config_overrides=config_overrides,
                bundle_ids=bundle_ids,
                owner=owner,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("bundles",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_workspace_directories(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        directory_ids: Optional[
            "capo_workspaces.types.directory_id_list.DirectoryIdList"
        ] = None,
        workspace_directory_names: Optional[
            "capo_workspaces.types.workspace_directory_name_list.WorkspaceDirectoryNameList"
        ] = None,
        limit: Optional["capo_workspaces.types.limit.Limit"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
        filters: Optional[
            "capo_workspaces.types.describe_workspace_directories_filter_list.DescribeWorkspaceDirectoriesFilterList"
        ] = None,
    ) -> "capo_workspaces.types.describe_workspace_directories_result.DescribeWorkspaceDirectoriesResult":
        """<p>Describes the available directories that are registered with Amazon WorkSpaces.</p>

        Args:
            directory_ids (list[str], optional): <p>The identifiers of the directories. If the value is null, all directories are retrieved.</p>
            workspace_directory_names (list[str], optional): <p>The names of the WorkSpace directories.</p>
            limit (int, optional): <p>The maximum number of directories to return.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>
            filters (list[capo_workspaces.types.describe_workspace_directories_filter.DescribeWorkspaceDirectoriesFilter], optional): <p>The filter condition for the WorkSpaces.</p>

        Raises:
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_workspace_directories_request.DescribeWorkspaceDirectoriesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_workspace_directories_result.DescribeWorkspaceDirectoriesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspace_directories

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspace_directories.async_describe_workspace_directories(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspace_directories

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspace_directories.async_describe_workspace_directories(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeWorkspaceDirectories")
        )
        input_: capo_workspaces.types.describe_workspace_directories_request.DescribeWorkspaceDirectoriesRequest = {}
        if directory_ids is not None:
            input_["directory_ids"] = directory_ids
        if workspace_directory_names is not None:
            input_["workspace_directory_names"] = workspace_directory_names
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token
        if filters is not None:
            input_["filters"] = filters

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_describe_workspace_directories(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        directory_ids: Optional[
            "capo_workspaces.types.directory_id_list.DirectoryIdList"
        ] = None,
        workspace_directory_names: Optional[
            "capo_workspaces.types.workspace_directory_name_list.WorkspaceDirectoryNameList"
        ] = None,
        limit: Optional["capo_workspaces.types.limit.Limit"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
        filters: Optional[
            "capo_workspaces.types.describe_workspace_directories_filter_list.DescribeWorkspaceDirectoriesFilterList"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces.types.workspace_directory.WorkspaceDirectory]":
        _token = next_token
        while True:
            _response = await self.describe_workspace_directories(
                config_overrides=config_overrides,
                directory_ids=directory_ids,
                workspace_directory_names=workspace_directory_names,
                limit=limit,
                next_token=_token,
                filters=filters,
            )
            _page = _resolve_path(_response, ("directories",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_workspace_image_permissions(
        self,
        *,
        image_id: "capo_workspaces.types.workspace_image_id.WorkspaceImageId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit.Limit"] = None,
    ) -> "capo_workspaces.types.describe_workspace_image_permissions_result.DescribeWorkspaceImagePermissionsResult":
        """<p>Describes the permissions that the owner of an image has granted to other Amazon Web Services accounts for an image.</p>

        Args:
            image_id (str): <p>The identifier of the image.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>
            max_results (int, optional): <p>The maximum number of items to return.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_workspace_image_permissions_request.DescribeWorkspaceImagePermissionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_workspace_image_permissions_result.DescribeWorkspaceImagePermissionsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspace_image_permissions

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspace_image_permissions.async_describe_workspace_image_permissions(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspace_image_permissions

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspace_image_permissions.async_describe_workspace_image_permissions(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeWorkspaceImagePermissions")
        )
        input_: capo_workspaces.types.describe_workspace_image_permissions_request.DescribeWorkspaceImagePermissionsRequest = {
            "image_id": image_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_workspace_images(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        image_ids: Optional[
            "capo_workspaces.types.workspace_image_id_list.WorkspaceImageIdList"
        ] = None,
        image_type: Optional["capo_workspaces.types.image_type.ImageType"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit.Limit"] = None,
    ) -> "capo_workspaces.types.describe_workspace_images_result.DescribeWorkspaceImagesResult":
        """<p>Retrieves a list that describes one or more specified images, if the image identifiers are provided. Otherwise, all images in the account are described. </p>

        Args:
            image_ids (list[str], optional): <p>The identifier of the image.</p>
            image_type (capo_workspaces.types.image_type.ImageType, optional): <p>The type (owned or shared) of the image.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>
            max_results (int, optional): <p>The maximum number of items to return.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_workspace_images_request.DescribeWorkspaceImagesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_workspace_images_result.DescribeWorkspaceImagesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspace_images

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspace_images.async_describe_workspace_images(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspace_images

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspace_images.async_describe_workspace_images(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeWorkspaceImages")
        )
        input_: capo_workspaces.types.describe_workspace_images_request.DescribeWorkspaceImagesRequest = {}
        if image_ids is not None:
            input_["image_ids"] = image_ids
        if image_type is not None:
            input_["image_type"] = image_type
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_workspaces(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        workspace_ids: Optional[
            "capo_workspaces.types.workspace_id_list.WorkspaceIdList"
        ] = None,
        directory_id: Optional["capo_workspaces.types.directory_id.DirectoryId"] = None,
        user_name: Optional["capo_workspaces.types.user_name.UserName"] = None,
        bundle_id: Optional["capo_workspaces.types.bundle_id.BundleId"] = None,
        limit: Optional["capo_workspaces.types.limit.Limit"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
        workspace_name: Optional[
            "capo_workspaces.types.workspace_name.WorkspaceName"
        ] = None,
    ) -> "capo_workspaces.types.describe_workspaces_result.DescribeWorkspacesResult":
        """<p>Describes the specified WorkSpaces.</p> <p>You can filter the results by using the bundle identifier, directory identifier, or owner, but you can specify only one filter at a time.</p>

        Args:
            workspace_ids (list[str], optional): <p>The identifiers of the WorkSpaces. You cannot combine this parameter with any other filter.</p> <p>Because the <a>CreateWorkspaces</a> operation is asynchronous, the identifier it returns is not immediately available. If you immediately call <a>DescribeWorkspaces</a> with this identifier, no information is returned.</p>
            directory_id (str, optional): <p>The identifier of the directory. In addition, you can optionally specify a specific directory user (see <code>UserName</code>). You cannot combine this parameter with any other filter.</p>
            user_name (str, optional): <p>The name of the directory user. You must specify this parameter with <code>DirectoryId</code>.</p>
            bundle_id (str, optional): <p>The identifier of the bundle. All WorkSpaces that are created from this bundle are retrieved. You cannot combine this parameter with any other filter.</p>
            limit (int, optional): <p>The maximum number of items to return.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>
            workspace_name (str, optional): <p>The name of the user-decoupled WorkSpace.</p>

        Raises:
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_unavailable_exception.ResourceUnavailableException: <p>The specified resource is not available.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_workspaces_request.DescribeWorkspacesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_workspaces_result.DescribeWorkspacesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspaces.async_describe_workspaces(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspaces.async_describe_workspaces(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeWorkspaces")
        )
        input_: capo_workspaces.types.describe_workspaces_request.DescribeWorkspacesRequest = {}
        if workspace_ids is not None:
            input_["workspace_ids"] = workspace_ids
        if directory_id is not None:
            input_["directory_id"] = directory_id
        if user_name is not None:
            input_["user_name"] = user_name
        if bundle_id is not None:
            input_["bundle_id"] = bundle_id
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token
        if workspace_name is not None:
            input_["workspace_name"] = workspace_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_describe_workspaces(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        workspace_ids: Optional[
            "capo_workspaces.types.workspace_id_list.WorkspaceIdList"
        ] = None,
        directory_id: Optional["capo_workspaces.types.directory_id.DirectoryId"] = None,
        user_name: Optional["capo_workspaces.types.user_name.UserName"] = None,
        bundle_id: Optional["capo_workspaces.types.bundle_id.BundleId"] = None,
        limit: Optional["capo_workspaces.types.limit.Limit"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
        workspace_name: Optional[
            "capo_workspaces.types.workspace_name.WorkspaceName"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces.types.workspace.Workspace]":
        _token = next_token
        while True:
            _response = await self.describe_workspaces(
                config_overrides=config_overrides,
                workspace_ids=workspace_ids,
                directory_id=directory_id,
                user_name=user_name,
                bundle_id=bundle_id,
                limit=limit,
                next_token=_token,
                workspace_name=workspace_name,
            )
            _page = _resolve_path(_response, ("workspaces",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_workspaces_connection_status(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        workspace_ids: Optional[
            "capo_workspaces.types.workspace_id_list.WorkspaceIdList"
        ] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_workspaces.types.describe_workspaces_connection_status_result.DescribeWorkspacesConnectionStatusResult":
        """<p>Describes the connection status of the specified WorkSpaces.</p>

        Args:
            workspace_ids (list[str], optional): <p>The identifiers of the WorkSpaces. You can specify up to 25 WorkSpaces.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>

        Raises:
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_workspaces_connection_status_request.DescribeWorkspacesConnectionStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_workspaces_connection_status_result.DescribeWorkspacesConnectionStatusResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspaces_connection_status

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspaces_connection_status.async_describe_workspaces_connection_status(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspaces_connection_status

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspaces_connection_status.async_describe_workspaces_connection_status(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeWorkspacesConnectionStatus")
        )
        input_: capo_workspaces.types.describe_workspaces_connection_status_request.DescribeWorkspacesConnectionStatusRequest = {}
        if workspace_ids is not None:
            input_["workspace_ids"] = workspace_ids
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_workspace_snapshots(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.describe_workspace_snapshots_result.DescribeWorkspaceSnapshotsResult":
        """<p>Describes the snapshots for the specified WorkSpace.</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_workspace_snapshots_request.DescribeWorkspaceSnapshotsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_workspace_snapshots_result.DescribeWorkspaceSnapshotsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspace_snapshots

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspace_snapshots.async_describe_workspace_snapshots(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspace_snapshots

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspace_snapshots.async_describe_workspace_snapshots(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeWorkspaceSnapshots")
        )
        input_: capo_workspaces.types.describe_workspace_snapshots_request.DescribeWorkspaceSnapshotsRequest = {
            "workspace_id": workspace_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_workspaces_pools(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        pool_ids: Optional[
            "capo_workspaces.types.workspaces_pool_ids.WorkspacesPoolIds"
        ] = None,
        filters: Optional[
            "capo_workspaces.types.describe_workspaces_pools_filters.DescribeWorkspacesPoolsFilters"
        ] = None,
        limit: Optional["capo_workspaces.types.limit.Limit"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_workspaces.types.describe_workspaces_pools_result.DescribeWorkspacesPoolsResult":
        """<note> <p>End of support notice: On December 31, 2027, Amazon Web Services will end support for Amazon WorkSpaces Pools. After December 31, 2027, you will no longer be able to access the Amazon WorkSpaces Pools console or Amazon WorkSpaces Pools resources. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/wsp-pools-end-of-support.html">Amazon WorkSpaces Pools end of support</a>. </p> </note> <p>Describes the specified WorkSpaces Pools.</p>

        Args:
            pool_ids (list[str], optional): <p>The identifier of the WorkSpaces Pools.</p>
            filters (list[capo_workspaces.types.describe_workspaces_pools_filter.DescribeWorkspacesPoolsFilter], optional): <p>The filter conditions for the WorkSpaces Pool to return.</p>
            limit (int, optional): <p>The maximum number of items to return.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_workspaces_pools_request.DescribeWorkspacesPoolsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_workspaces_pools_result.DescribeWorkspacesPoolsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspaces_pools

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspaces_pools.async_describe_workspaces_pools(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspaces_pools

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspaces_pools.async_describe_workspaces_pools(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeWorkspacesPools")
        )
        input_: capo_workspaces.types.describe_workspaces_pools_request.DescribeWorkspacesPoolsRequest = {}
        if pool_ids is not None:
            input_["pool_ids"] = pool_ids
        if filters is not None:
            input_["filters"] = filters
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_workspaces_pool_sessions(
        self,
        *,
        pool_id: "capo_workspaces.types.workspaces_pool_id.WorkspacesPoolId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        user_id: Optional[
            "capo_workspaces.types.workspaces_pool_user_id.WorkspacesPoolUserId"
        ] = None,
        limit: Optional["capo_workspaces.types.limit50.Limit50"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_workspaces.types.describe_workspaces_pool_sessions_result.DescribeWorkspacesPoolSessionsResult":
        """<note> <p>End of support notice: On December 31, 2027, Amazon Web Services will end support for Amazon WorkSpaces Pools. After December 31, 2027, you will no longer be able to access the Amazon WorkSpaces Pools console or Amazon WorkSpaces Pools resources. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/wsp-pools-end-of-support.html">Amazon WorkSpaces Pools end of support</a>. </p> </note> <p>Retrieves a list that describes the streaming sessions for a specified pool.</p>

        Args:
            pool_id (str): <p>The identifier of the pool.</p>
            user_id (str, optional): <p>The identifier of the user.</p>
            limit (int, optional): <p>The maximum size of each page of results. The default value is 20 and the maximum value is 50.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.describe_workspaces_pool_sessions_request.DescribeWorkspacesPoolSessionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.describe_workspaces_pool_sessions_result.DescribeWorkspacesPoolSessionsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspaces_pool_sessions

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.describe_workspaces_pool_sessions.async_describe_workspaces_pool_sessions(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspaces_pool_sessions

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.describe_workspaces_pool_sessions.async_describe_workspaces_pool_sessions(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeWorkspacesPoolSessions")
        )
        input_: capo_workspaces.types.describe_workspaces_pool_sessions_request.DescribeWorkspacesPoolSessionsRequest = {
            "pool_id": pool_id
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_account_models(
        self,
        *,
        model_ids: "capo_workspaces.types.account_model_id_list.AccountModelIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.disassociate_account_models_result.DisassociateAccountModelsResult":
        """<p>Removes models from your account's model list. The operation ignores models that aren't on the list. WorkSpaces and persona configurations that use a removed model continue to reference it in their configuration, but the service blocks requests to the model. Your account must keep at least one model. If the request would remove the last model, the operation returns <code>ValidationException</code>.</p>

        Args:
            model_ids (list[str]): <p>The identifiers of the models to remove from your account's model list.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Removing models from an account
            The following example removes two models from the account's model list.

            >>> await client.disassociate_account_models(model_ids=['anthropic.claude-opus-5-5', 'anthropic.claude-haiku-5-5'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.disassociate_account_models_request.DisassociateAccountModelsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.disassociate_account_models_result.DisassociateAccountModelsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.disassociate_account_models

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.disassociate_account_models.async_disassociate_account_models(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.disassociate_account_models

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.disassociate_account_models.async_disassociate_account_models(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateAccountModels")
        )
        input_: capo_workspaces.types.disassociate_account_models_request.DisassociateAccountModelsRequest = {
            "model_ids": model_ids
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_connection_alias(
        self,
        *,
        alias_id: "capo_workspaces.types.connection_alias_id.ConnectionAliasId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.disassociate_connection_alias_result.DisassociateConnectionAliasResult":
        """<p>Disassociates a connection alias from a directory. Disassociating a connection alias disables cross-Region redirection between two directories in different Regions. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/cross-region-redirection.html"> Cross-Region Redirection for Amazon WorkSpaces</a>.</p> <note> <p>Before performing this operation, call <a href="https://docs.aws.amazon.com/workspaces/latest/api/API_DescribeConnectionAliases.html"> DescribeConnectionAliases</a> to make sure that the current state of the connection alias is <code>CREATED</code>.</p> </note>

        Args:
            alias_id (str): <p>The identifier of the connection alias to disassociate.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.disassociate_connection_alias_request.DisassociateConnectionAliasRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.disassociate_connection_alias_result.DisassociateConnectionAliasResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.disassociate_connection_alias

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.disassociate_connection_alias.async_disassociate_connection_alias(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.disassociate_connection_alias

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.disassociate_connection_alias.async_disassociate_connection_alias(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateConnectionAlias")
        )
        input_: capo_workspaces.types.disassociate_connection_alias_request.DisassociateConnectionAliasRequest = {
            "alias_id": alias_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_ip_groups(
        self,
        *,
        directory_id: "capo_workspaces.types.directory_id.DirectoryId",
        group_ids: "capo_workspaces.types.ip_group_id_list.IpGroupIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> (
        "capo_workspaces.types.disassociate_ip_groups_result.DisassociateIpGroupsResult"
    ):
        """<p>Disassociates the specified IP access control group from the specified directory.</p>

        Args:
            directory_id (str): <p>The identifier of the directory.</p>
            group_ids (list[str]): <p>The identifiers of one or more IP access control groups.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.disassociate_ip_groups_request.DisassociateIpGroupsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.disassociate_ip_groups_result.DisassociateIpGroupsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.disassociate_ip_groups

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.disassociate_ip_groups.async_disassociate_ip_groups(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.disassociate_ip_groups

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.disassociate_ip_groups.async_disassociate_ip_groups(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateIpGroups")
        )
        input_: capo_workspaces.types.disassociate_ip_groups_request.DisassociateIpGroupsRequest = {
            "directory_id": directory_id,
            "group_ids": group_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_workspace_agentic_connectors(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        agentic_connector_ids: "capo_workspaces.types.workspace_agentic_connector_id_list.WorkspaceAgenticConnectorIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.disassociate_workspace_agentic_connectors_result.DisassociateWorkspaceAgenticConnectorsResult":
        """<p>Disassociates agentic connectors from the specified WorkSpace. The operation ignores connectors that aren't associated with the WorkSpace. If the WorkSpace is in a state that doesn't allow the change, the operation returns <code>ConflictException</code>.</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>
            agentic_connector_ids (list[str]): <p>The identifiers of the connectors to disassociate.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Removing a connector from a WorkSpace
            The following example removes a connector from an agentic WorkSpace.

            >>> await client.disassociate_workspace_agentic_connectors(workspace_id='ws-dk1example1', agentic_connector_ids=['wsacn-jira'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.disassociate_workspace_agentic_connectors_request.DisassociateWorkspaceAgenticConnectorsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.disassociate_workspace_agentic_connectors_result.DisassociateWorkspaceAgenticConnectorsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.disassociate_workspace_agentic_connectors

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.disassociate_workspace_agentic_connectors.async_disassociate_workspace_agentic_connectors(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.disassociate_workspace_agentic_connectors

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.disassociate_workspace_agentic_connectors.async_disassociate_workspace_agentic_connectors(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateWorkspaceAgenticConnectors")
        )
        input_: capo_workspaces.types.disassociate_workspace_agentic_connectors_request.DisassociateWorkspaceAgenticConnectorsRequest = {
            "workspace_id": workspace_id,
            "agentic_connector_ids": agentic_connector_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_workspace_agentic_contexts(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        agentic_context_ids: "capo_workspaces.types.workspace_agentic_context_id_list.WorkspaceAgenticContextIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.disassociate_workspace_agentic_contexts_result.DisassociateWorkspaceAgenticContextsResult":
        """<p>Disassociates agentic contexts from the specified WorkSpace. The operation ignores contexts that aren't associated with the WorkSpace. If the WorkSpace is in a state that doesn't allow the change, the operation returns <code>ConflictException</code>.</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>
            agentic_context_ids (list[str]): <p>The identifiers of the contexts to disassociate.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Removing a context from a WorkSpace
            The following example removes a context from an agentic WorkSpace.

            >>> await client.disassociate_workspace_agentic_contexts(workspace_id='ws-dk1example1', agentic_context_ids=['wsactx-e5f6g7h8'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.disassociate_workspace_agentic_contexts_request.DisassociateWorkspaceAgenticContextsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.disassociate_workspace_agentic_contexts_result.DisassociateWorkspaceAgenticContextsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.disassociate_workspace_agentic_contexts

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.disassociate_workspace_agentic_contexts.async_disassociate_workspace_agentic_contexts(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.disassociate_workspace_agentic_contexts

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.disassociate_workspace_agentic_contexts.async_disassociate_workspace_agentic_contexts(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateWorkspaceAgenticContexts")
        )
        input_: capo_workspaces.types.disassociate_workspace_agentic_contexts_request.DisassociateWorkspaceAgenticContextsRequest = {
            "workspace_id": workspace_id,
            "agentic_context_ids": agentic_context_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_workspace_application(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        application_id: "capo_workspaces.types.work_space_application_id.WorkSpaceApplicationId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.disassociate_workspace_application_result.DisassociateWorkspaceApplicationResult":
        """<p>Disassociates the specified application from a WorkSpace.</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>
            application_id (str): <p>The identifier of the application.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_in_use_exception.ResourceInUseException: <p>The specified resource is currently in use.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.disassociate_workspace_application_request.DisassociateWorkspaceApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.disassociate_workspace_application_result.DisassociateWorkspaceApplicationResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.disassociate_workspace_application

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.disassociate_workspace_application.async_disassociate_workspace_application(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.disassociate_workspace_application

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.disassociate_workspace_application.async_disassociate_workspace_application(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateWorkspaceApplication")
        )
        input_: capo_workspaces.types.disassociate_workspace_application_request.DisassociateWorkspaceApplicationRequest = {
            "workspace_id": workspace_id,
            "application_id": application_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_workspace_models(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        model_ids: "capo_workspaces.types.workspace_model_id_list.WorkspaceModelIdList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.disassociate_workspace_models_result.DisassociateWorkspaceModelsResult":
        """<p>Disassociates models from the specified WorkSpace. The operation ignores models that aren't associated with the WorkSpace. A WorkSpace must keep at least one model. If the request would remove the last model, the operation returns <code>ValidationException</code>. If the WorkSpace is in a state that doesn't allow the change, the operation returns <code>ConflictException</code>.</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>
            model_ids (list[str]): <p>The identifiers of the models to disassociate.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Removing a model from a WorkSpace
            The following example removes a model from an agentic WorkSpace.

            >>> await client.disassociate_workspace_models(workspace_id='ws-dk1example1', model_ids=['anthropic.claude-opus-5-5'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.disassociate_workspace_models_request.DisassociateWorkspaceModelsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.disassociate_workspace_models_result.DisassociateWorkspaceModelsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.disassociate_workspace_models

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.disassociate_workspace_models.async_disassociate_workspace_models(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.disassociate_workspace_models

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.disassociate_workspace_models.async_disassociate_workspace_models(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateWorkspaceModels")
        )
        input_: capo_workspaces.types.disassociate_workspace_models_request.DisassociateWorkspaceModelsRequest = {
            "workspace_id": workspace_id,
            "model_ids": model_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_account_link(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        link_id: Optional["capo_workspaces.types.link_id.LinkId"] = None,
        linked_account_id: Optional[
            "capo_workspaces.types.aws_account.AwsAccount"
        ] = None,
    ) -> "capo_workspaces.types.get_account_link_result.GetAccountLinkResult":
        """<p>Retrieves account link information.</p>

        Args:
            link_id (str, optional): <p>The identifier of the account to link.</p>
            linked_account_id (str, optional): <p>The identifier of the account link</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.internal_server_exception.InternalServerException: <p>An unexpected server error occurred. Retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.get_account_link_request.GetAccountLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.get_account_link_result.GetAccountLinkResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.get_account_link

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.get_account_link.async_get_account_link(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.get_account_link

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.get_account_link.async_get_account_link(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAccountLink")
        )
        input_: capo_workspaces.types.get_account_link_request.GetAccountLinkRequest = {}
        if link_id is not None:
            input_["link_id"] = link_id
        if linked_account_id is not None:
            input_["linked_account_id"] = linked_account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agentic_account_setup(
        self, *, config_overrides: Optional[AsyncWorkSpacesClientConfig] = None
    ) -> "capo_workspaces.types.get_agentic_account_setup_result.GetAgenticAccountSetupResult":
        """<p>Describes the agentic setup of your account in the current Region. If you haven't set up your account, the status is <code>NOT_SET_UP</code>.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Checking the agentic setup status of an account
            The following example returns the agentic setup status of the calling account.

            >>> await client.get_agentic_account_setup()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.get_agentic_account_setup_request.GetAgenticAccountSetupRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.get_agentic_account_setup_result.GetAgenticAccountSetupResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.get_agentic_account_setup

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.get_agentic_account_setup.async_get_agentic_account_setup(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.get_agentic_account_setup

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.get_agentic_account_setup.async_get_agentic_account_setup(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAgenticAccountSetup")
        )
        input_: capo_workspaces.types.get_agentic_account_setup_request.GetAgenticAccountSetupRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agentic_context(
        self,
        *,
        agentic_context_id: "capo_workspaces.types.agentic_context_id.AgenticContextId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.get_agentic_context_result.GetAgenticContextResult":
        """<p>Describes an agentic context, including its body.</p>

        Args:
            agentic_context_id (str): <p>The identifier of the context.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Getting a context
            The following example gets a context, including its body.

            >>> await client.get_agentic_context(agentic_context_id='wsactx-a1b2c3d4')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.get_agentic_context_request.GetAgenticContextRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.get_agentic_context_result.GetAgenticContextResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.get_agentic_context

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.get_agentic_context.async_get_agentic_context(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.get_agentic_context

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.get_agentic_context.async_get_agentic_context(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_workspaces.types.get_agentic_context_result.GetAgenticContextResult",
        ) -> dict[str, Any]:
            import capo_workspaces.types.get_agentic_context_result

            return capo_workspaces.types.get_agentic_context_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAgenticContext", redact_output=_redact_output),
        )
        input_: capo_workspaces.types.get_agentic_context_request.GetAgenticContextRequest = {
            "agentic_context_id": agentic_context_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agentic_workspace_configuration(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.get_agentic_workspace_configuration_result.GetAgenticWorkspaceConfigurationResult":
        """<p>Describes the agentic configuration of the specified WorkSpace, including its models, agent runtime, connectors, contexts, enforced policies, and agent health.</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Getting the agentic configuration of a WorkSpace
            The following example gets the models, agent runtime, connectors, contexts, enforced policies, and agent health of a WorkSpace.

            >>> await client.get_agentic_workspace_configuration(workspace_id='ws-dk1example1')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.get_agentic_workspace_configuration_request.GetAgenticWorkspaceConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.get_agentic_workspace_configuration_result.GetAgenticWorkspaceConfigurationResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.get_agentic_workspace_configuration

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.get_agentic_workspace_configuration.async_get_agentic_workspace_configuration(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.get_agentic_workspace_configuration

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.get_agentic_workspace_configuration.async_get_agentic_workspace_configuration(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAgenticWorkspaceConfiguration")
        )
        input_: capo_workspaces.types.get_agentic_workspace_configuration_request.GetAgenticWorkspaceConfigurationRequest = {
            "workspace_id": workspace_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def import_client_branding(
        self,
        *,
        resource_id: "capo_workspaces.types.directory_id.DirectoryId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        device_type_windows: Optional[
            "capo_workspaces.types.default_import_client_branding_attributes.DefaultImportClientBrandingAttributes"
        ] = None,
        device_type_osx: Optional[
            "capo_workspaces.types.default_import_client_branding_attributes.DefaultImportClientBrandingAttributes"
        ] = None,
        device_type_android: Optional[
            "capo_workspaces.types.default_import_client_branding_attributes.DefaultImportClientBrandingAttributes"
        ] = None,
        device_type_ios: Optional[
            "capo_workspaces.types.ios_import_client_branding_attributes.IosImportClientBrandingAttributes"
        ] = None,
        device_type_linux: Optional[
            "capo_workspaces.types.default_import_client_branding_attributes.DefaultImportClientBrandingAttributes"
        ] = None,
        device_type_web: Optional[
            "capo_workspaces.types.default_import_client_branding_attributes.DefaultImportClientBrandingAttributes"
        ] = None,
    ) -> (
        "capo_workspaces.types.import_client_branding_result.ImportClientBrandingResult"
    ):
        """<p>Imports client branding. Client branding allows you to customize your WorkSpace's client login portal. You can tailor your login portal company logo, the support email address, support link, link to reset password, and a custom message for users trying to sign in.</p> <p>After you import client branding, the default branding experience for the specified platform type is replaced with the imported experience</p> <note> <ul> <li> <p>You must specify at least one platform type when importing client branding.</p> </li> <li> <p>You can import up to 6 MB of data with each request. If your request exceeds this limit, you can import client branding for different platform types using separate requests.</p> </li> <li> <p>In each platform type, the <code>SupportEmail</code> and <code>SupportLink</code> parameters are mutually exclusive. You can specify only one parameter for each platform type, but not both.</p> </li> <li> <p>Imported data can take up to a minute to appear in the WorkSpaces client.</p> </li> </ul> </note>

        Args:
            resource_id (str): <p>The directory identifier of the WorkSpace for which you want to import client branding.</p>
            device_type_windows (capo_workspaces.types.default_import_client_branding_attributes.DefaultImportClientBrandingAttributes, optional): <p>The branding information to import for Windows devices.</p>
            device_type_osx (capo_workspaces.types.default_import_client_branding_attributes.DefaultImportClientBrandingAttributes, optional): <p>The branding information to import for macOS devices.</p>
            device_type_android (capo_workspaces.types.default_import_client_branding_attributes.DefaultImportClientBrandingAttributes, optional): <p>The branding information to import for Android devices.</p>
            device_type_ios (capo_workspaces.types.ios_import_client_branding_attributes.IosImportClientBrandingAttributes, optional): <p>The branding information to import for iOS devices.</p>
            device_type_linux (capo_workspaces.types.default_import_client_branding_attributes.DefaultImportClientBrandingAttributes, optional): <p>The branding information to import for Linux devices.</p>
            device_type_web (capo_workspaces.types.default_import_client_branding_attributes.DefaultImportClientBrandingAttributes, optional): <p>The branding information to import for web access.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.import_client_branding_request.ImportClientBrandingRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.import_client_branding_result.ImportClientBrandingResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.import_client_branding

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.import_client_branding.async_import_client_branding(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.import_client_branding

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.import_client_branding.async_import_client_branding(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ImportClientBranding")
        )
        input_: capo_workspaces.types.import_client_branding_request.ImportClientBrandingRequest = {
            "resource_id": resource_id
        }
        if device_type_windows is not None:
            input_["device_type_windows"] = device_type_windows
        if device_type_osx is not None:
            input_["device_type_osx"] = device_type_osx
        if device_type_android is not None:
            input_["device_type_android"] = device_type_android
        if device_type_ios is not None:
            input_["device_type_ios"] = device_type_ios
        if device_type_linux is not None:
            input_["device_type_linux"] = device_type_linux
        if device_type_web is not None:
            input_["device_type_web"] = device_type_web

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def import_custom_workspace_image(
        self,
        *,
        image_name: "capo_workspaces.types.workspace_image_name.WorkspaceImageName",
        image_description: "capo_workspaces.types.workspace_image_description.WorkspaceImageDescription",
        compute_type: "capo_workspaces.types.image_compute_type.ImageComputeType",
        protocol: "capo_workspaces.types.custom_image_protocol.CustomImageProtocol",
        image_source: "capo_workspaces.types.image_source_identifier.ImageSourceIdentifier",
        infrastructure_configuration_arn: "capo_workspaces.types.infrastructure_configuration_arn.InfrastructureConfigurationArn",
        platform: "capo_workspaces.types.platform.Platform",
        os_version: "capo_workspaces.types.os_version.OSVersion",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        tags: Optional["capo_workspaces.types.tag_list.TagList"] = None,
        image_validation_mode: Optional[
            "capo_workspaces.types.image_validation_mode.ImageValidationMode"
        ] = None,
    ) -> "capo_workspaces.types.import_custom_workspace_image_result.ImportCustomWorkspaceImageResult":
        """<p>Imports the specified Windows 10 or 11 Bring Your Own License (BYOL) image into Amazon WorkSpaces using EC2 Image Builder. The image must be an already licensed image that is in your Amazon Web Services account, and you must own the image. For more information about creating BYOL images, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/byol-windows-images.html"> Bring Your Own Windows Desktop Licenses</a>. </p>

        Args:
            image_name (str): <p>The name of the WorkSpace image.</p>
            image_description (str): <p>The description of the WorkSpace image.</p>
            compute_type (capo_workspaces.types.image_compute_type.ImageComputeType): <p>The supported compute type for the WorkSpace image.</p>
            protocol (capo_workspaces.types.custom_image_protocol.CustomImageProtocol): <p>The supported protocol for the WorkSpace image. Windows 11 does not support PCOIP protocol.</p>
            image_source (capo_workspaces.types.image_source_identifier.ImageSourceIdentifier): <p>The options for image import source.</p>
            infrastructure_configuration_arn (str): <p>The infrastructure configuration ARN that specifies how the WorkSpace image is built.</p>
            platform (capo_workspaces.types.platform.Platform): <p>The platform for the WorkSpace image source.</p>
            os_version (capo_workspaces.types.os_version.OSVersion): <p>The OS version for the WorkSpace image source.</p>
            tags (list[capo_workspaces.types.tag.Tag], optional): <p>The resource tags. Each WorkSpaces resource can have a maximum of 50 tags.</p>
            image_validation_mode (capo_workspaces.types.image_validation_mode.ImageValidationMode, optional): <p>The image validation mode for the WorkSpace image import.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.import_custom_workspace_image_request.ImportCustomWorkspaceImageRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.import_custom_workspace_image_result.ImportCustomWorkspaceImageResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.import_custom_workspace_image

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.import_custom_workspace_image.async_import_custom_workspace_image(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.import_custom_workspace_image

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.import_custom_workspace_image.async_import_custom_workspace_image(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ImportCustomWorkspaceImage")
        )
        input_: capo_workspaces.types.import_custom_workspace_image_request.ImportCustomWorkspaceImageRequest = {
            "image_name": image_name,
            "image_description": image_description,
            "compute_type": compute_type,
            "protocol": protocol,
            "image_source": image_source,
            "infrastructure_configuration_arn": infrastructure_configuration_arn,
            "platform": platform,
            "os_version": os_version,
        }
        if tags is not None:
            input_["tags"] = tags
        if image_validation_mode is not None:
            input_["image_validation_mode"] = image_validation_mode

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def import_workspace_image(
        self,
        *,
        ec2_image_id: "capo_workspaces.types.ec2_image_id.Ec2ImageId",
        ingestion_process: "capo_workspaces.types.workspace_image_ingestion_process.WorkspaceImageIngestionProcess",
        image_name: "capo_workspaces.types.workspace_image_name.WorkspaceImageName",
        image_description: "capo_workspaces.types.workspace_image_description.WorkspaceImageDescription",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        tags: Optional["capo_workspaces.types.tag_list.TagList"] = None,
        applications: Optional[
            "capo_workspaces.types.application_list.ApplicationList"
        ] = None,
    ) -> (
        "capo_workspaces.types.import_workspace_image_result.ImportWorkspaceImageResult"
    ):
        """<p>Imports the specified Windows 10 or 11 Bring Your Own License (BYOL) image into Amazon WorkSpaces. The image must be an already licensed Amazon EC2 image that is in your Amazon Web Services account, and you must own the image. For more information about creating BYOL images, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/byol-windows-images.html"> Bring Your Own Windows Desktop Licenses</a>.</p>

        Args:
            ec2_image_id (str): <p>The identifier of the EC2 image.</p>
            ingestion_process (capo_workspaces.types.workspace_image_ingestion_process.WorkspaceImageIngestionProcess): <p>The ingestion process to be used when importing the image, depending on which protocol you want to use for your BYOL Workspace image, either PCoIP, WSP, or bring your own protocol (BYOP). To use DCV, specify a value that ends in <code>_WSP</code>. To use PCoIP, specify a value that does not end in <code>_WSP</code>. To use BYOP, specify a value that ends in <code>_BYOP</code>.</p> <p>For non-GPU-enabled bundles (bundles other than Graphics or GraphicsPro), specify <code>BYOL_REGULAR</code>, <code>BYOL_REGULAR_WSP</code>, or <code>BYOL_REGULAR_BYOP</code>, depending on the protocol.</p> <note> <p>The <code>BYOL_REGULAR_BYOP</code> and <code>BYOL_GRAPHICS_G4DN_BYOP</code> values are only supported by Amazon WorkSpaces Core. Contact your account team to be allow-listed to use these values. For more information, see <a href="http://aws.amazon.com/workspaces/core/">Amazon WorkSpaces Core</a>.</p> </note>
            image_name (str): <p>The name of the WorkSpace image.</p>
            image_description (str): <p>The description of the WorkSpace image.</p>
            tags (list[capo_workspaces.types.tag.Tag], optional): <p>The tags. Each WorkSpaces resource can have a maximum of 50 tags.</p>
            applications (list[capo_workspaces.types.application.Application], optional): <p>If specified, the version of Microsoft Office to subscribe to. Valid only for Windows 10 and 11 BYOL images. For more information about subscribing to Office for BYOL images, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/byol-windows-images.html"> Bring Your Own Windows Desktop Licenses</a>.</p> <note> <ul> <li> <p>Although this parameter is an array, only one item is allowed at this time.</p> </li> <li> <p>During the image import process, non-GPU DCV (formerly WSP) WorkSpaces with Windows 11 support only <code>Microsoft_Office_2019</code>. GPU DCV (formerly WSP) WorkSpaces with Windows 11 do not support Office installation.</p> </li> </ul> </note>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.import_workspace_image_request.ImportWorkspaceImageRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.import_workspace_image_result.ImportWorkspaceImageResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.import_workspace_image

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.import_workspace_image.async_import_workspace_image(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.import_workspace_image

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.import_workspace_image.async_import_workspace_image(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ImportWorkspaceImage")
        )
        input_: capo_workspaces.types.import_workspace_image_request.ImportWorkspaceImageRequest = {
            "ec2_image_id": ec2_image_id,
            "ingestion_process": ingestion_process,
            "image_name": image_name,
            "image_description": image_description,
        }
        if tags is not None:
            input_["tags"] = tags
        if applications is not None:
            input_["applications"] = applications

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_account_links(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        link_status_filter: Optional[
            "capo_workspaces.types.link_status_filter_list.LinkStatusFilterList"
        ] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit.Limit"] = None,
    ) -> "capo_workspaces.types.list_account_links_result.ListAccountLinksResult":
        """<p>Lists all account links.</p>

        Args:
            link_status_filter (list[capo_workspaces.types.account_link_status_enum.AccountLinkStatusEnum], optional): <p>Filters the account based on their link status.</p>
            next_token (str, optional): <p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>
            max_results (int, optional): <p>The maximum number of accounts to return.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.internal_server_exception.InternalServerException: <p>An unexpected server error occurred. Retry your request.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.list_account_links_request.ListAccountLinksRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.list_account_links_result.ListAccountLinksResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.list_account_links

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.list_account_links.async_list_account_links(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_account_links

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_account_links.async_list_account_links(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAccountLinks")
        )
        input_: capo_workspaces.types.list_account_links_request.ListAccountLinksRequest = {}
        if link_status_filter is not None:
            input_["link_status_filter"] = link_status_filter
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_account_links(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        link_status_filter: Optional[
            "capo_workspaces.types.link_status_filter_list.LinkStatusFilterList"
        ] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit.Limit"] = None,
    ) -> "AsyncIterator[capo_workspaces.types.account_link.AccountLink]":
        _token = next_token
        while True:
            _response = await self.list_account_links(
                config_overrides=config_overrides,
                link_status_filter=link_status_filter,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("account_links",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_account_models(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        max_results: Optional["capo_workspaces.types.limit100.Limit100"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_workspaces.types.list_account_models_result.ListAccountModelsResult":
        """<p>Lists the models on your account's model list, sorted by model ID. This operation is paginated. To get the next page, pass the <code>NextToken</code> from the previous response.</p>

        Args:
            max_results (int, optional): <p>The maximum number of items to return. Valid range: 1–100.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Listing the models on an account's model list
            The following example lists the models on the calling account's model list.

            >>> await client.list_account_models(max_results=25)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.list_account_models_request.ListAccountModelsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.list_account_models_result.ListAccountModelsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.list_account_models

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.list_account_models.async_list_account_models(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_account_models

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_account_models.async_list_account_models(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAccountModels")
        )
        input_: capo_workspaces.types.list_account_models_request.ListAccountModelsRequest = {}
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

    async def iter_list_account_models(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        max_results: Optional["capo_workspaces.types.limit100.Limit100"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces.types.account_model.AccountModel]":
        _token = next_token
        while True:
            _response = await self.list_account_models(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("models",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_agent_enforced_policies(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        owner: Optional[
            "capo_workspaces.types.resource_owner_type.ResourceOwnerType"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit100.Limit100"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_workspaces.types.list_agent_enforced_policies_result.ListAgentEnforcedPoliciesResult":
        """<p>Lists the agent-enforced policies that you can use, including policies that Amazon owns. This operation is paginated. To get the next page, pass the <code>NextToken</code> from the previous response.</p>

        Args:
            owner (capo_workspaces.types.resource_owner_type.ResourceOwnerType, optional): <p>If you specify this field, the operation returns only policies with this owner: <code>SELF</code> or <code>AMAZON</code>. Omit it to return both.</p>
            max_results (int, optional): <p>The maximum number of items to return. Valid range: 1–100.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Listing your agent-enforced policies
            The following example lists the agent-enforced policies that you created.

            >>> await client.list_agent_enforced_policies(owner='SELF', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.list_agent_enforced_policies_request.ListAgentEnforcedPoliciesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.list_agent_enforced_policies_result.ListAgentEnforcedPoliciesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.list_agent_enforced_policies

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.list_agent_enforced_policies.async_list_agent_enforced_policies(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_agent_enforced_policies

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_agent_enforced_policies.async_list_agent_enforced_policies(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgentEnforcedPolicies")
        )
        input_: capo_workspaces.types.list_agent_enforced_policies_request.ListAgentEnforcedPoliciesRequest = {}
        if owner is not None:
            input_["owner"] = owner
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

    async def iter_list_agent_enforced_policies(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        owner: Optional[
            "capo_workspaces.types.resource_owner_type.ResourceOwnerType"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit100.Limit100"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces.types.agent_enforced_policy_list_summary.AgentEnforcedPolicyListSummary]":
        _token = next_token
        while True:
            _response = await self.list_agent_enforced_policies(
                config_overrides=config_overrides,
                owner=owner,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("policy_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_agentic_connectors(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        activation_status: Optional[
            "capo_workspaces.types.agentic_connector_activation_status.AgenticConnectorActivationStatus"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit.Limit"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_workspaces.types.list_agentic_connectors_result.ListAgenticConnectorsResult":
        """<p>Lists the agentic connectors available to your account, with their activation status. This operation is paginated. To get the next page, pass the <code>NextToken</code> from the previous response.</p>

        Args:
            activation_status (capo_workspaces.types.agentic_connector_activation_status.AgenticConnectorActivationStatus, optional): <p>If you specify this field, the operation returns only connectors with this activation status. Omit it to return connectors in every status.</p>
            max_results (int, optional): <p>The maximum number of items to return. Valid range: 1–25. The default is 25.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Listing activated connectors
            The following example lists the connectors that are activated in the account.

            >>> await client.list_agentic_connectors(activation_status='ACTIVATED', max_results=25)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.list_agentic_connectors_request.ListAgenticConnectorsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.list_agentic_connectors_result.ListAgenticConnectorsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.list_agentic_connectors

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.list_agentic_connectors.async_list_agentic_connectors(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_agentic_connectors

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_agentic_connectors.async_list_agentic_connectors(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgenticConnectors")
        )
        input_: capo_workspaces.types.list_agentic_connectors_request.ListAgenticConnectorsRequest = {}
        if activation_status is not None:
            input_["activation_status"] = activation_status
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

    async def iter_list_agentic_connectors(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        activation_status: Optional[
            "capo_workspaces.types.agentic_connector_activation_status.AgenticConnectorActivationStatus"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit.Limit"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces.types.agentic_connector_summary.AgenticConnectorSummary]":
        _token = next_token
        while True:
            _response = await self.list_agentic_connectors(
                config_overrides=config_overrides,
                activation_status=activation_status,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("agentic_connector_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_agentic_contexts(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        context_type: Optional[
            "capo_workspaces.types.agentic_context_type.AgenticContextType"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit100.Limit100"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_workspaces.types.list_agentic_contexts_result.ListAgenticContextsResult":
        """<p>Lists the agentic contexts in your account. This operation is paginated. To get the next page, pass the <code>NextToken</code> from the previous response.</p>

        Args:
            context_type (capo_workspaces.types.agentic_context_type.AgenticContextType, optional): <p>If you specify this field, the operation returns only contexts of this type. Omit it to return contexts of every type. When you filter by type, a page can contain fewer than <code>MaxResults</code> items, or none, even when more results are available. Continue to call the operation until the response doesn't include a <code>NextToken</code>.</p>
            max_results (int, optional): <p>The maximum number of items to return. Valid range: 1–100.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Listing steering contexts
            The following example lists the steering contexts in the account.

            >>> await client.list_agentic_contexts(context_type='STEERING', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.list_agentic_contexts_request.ListAgenticContextsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.list_agentic_contexts_result.ListAgenticContextsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.list_agentic_contexts

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.list_agentic_contexts.async_list_agentic_contexts(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_agentic_contexts

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_agentic_contexts.async_list_agentic_contexts(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgenticContexts")
        )
        input_: capo_workspaces.types.list_agentic_contexts_request.ListAgenticContextsRequest = {}
        if context_type is not None:
            input_["context_type"] = context_type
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

    async def iter_list_agentic_contexts(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        context_type: Optional[
            "capo_workspaces.types.agentic_context_type.AgenticContextType"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit100.Limit100"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces.types.agentic_context_summary.AgenticContextSummary]":
        _token = next_token
        while True:
            _response = await self.list_agentic_contexts(
                config_overrides=config_overrides,
                context_type=context_type,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("agentic_context_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_agentic_persona_configurations(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        max_results: Optional["capo_workspaces.types.limit100.Limit100"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_workspaces.types.list_agentic_persona_configurations_result.ListAgenticPersonaConfigurationsResult":
        """<p>Lists the agentic persona configurations in your account. This operation is paginated. To get the next page, pass the <code>NextToken</code> from the previous response.</p>

        Args:
            max_results (int, optional): <p>The maximum number of items to return. Valid range: 1–100.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Listing persona configurations
            The following example lists the persona configurations in the account.

            >>> await client.list_agentic_persona_configurations(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.list_agentic_persona_configurations_request.ListAgenticPersonaConfigurationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.list_agentic_persona_configurations_result.ListAgenticPersonaConfigurationsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.list_agentic_persona_configurations

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.list_agentic_persona_configurations.async_list_agentic_persona_configurations(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_agentic_persona_configurations

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_agentic_persona_configurations.async_list_agentic_persona_configurations(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgenticPersonaConfigurations")
        )
        input_: capo_workspaces.types.list_agentic_persona_configurations_request.ListAgenticPersonaConfigurationsRequest = {}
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

    async def iter_list_agentic_persona_configurations(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        max_results: Optional["capo_workspaces.types.limit100.Limit100"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces.types.agentic_persona_configuration_summary.AgenticPersonaConfigurationSummary]":
        _token = next_token
        while True:
            _response = await self.list_agentic_persona_configurations(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(
                _response, ("agentic_persona_configuration_summaries",)
            )
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_available_management_cidr_ranges(
        self,
        *,
        management_cidr_range_constraint: "capo_workspaces.types.management_cidr_range_constraint.ManagementCidrRangeConstraint",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        max_results: Optional[
            "capo_workspaces.types.management_cidr_range_max_results.ManagementCidrRangeMaxResults"
        ] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_workspaces.types.list_available_management_cidr_ranges_result.ListAvailableManagementCidrRangesResult":
        """<p>Retrieves a list of IP address ranges, specified as IPv4 CIDR blocks, that you can use for the network management interface when you enable Bring Your Own License (BYOL). </p> <p>This operation can be run only by Amazon Web Services accounts that are enabled for BYOL. If your account isn't enabled for BYOL, you'll receive an <code>AccessDeniedException</code> error.</p> <p>The management network interface is connected to a secure Amazon WorkSpaces management network. It is used for interactive streaming of the WorkSpace desktop to Amazon WorkSpaces clients, and to allow Amazon WorkSpaces to manage the WorkSpace.</p>

        Args:
            management_cidr_range_constraint (str): <p>The IP address range to search. Specify an IP address range that is compatible with your network and in CIDR notation (that is, specify the range as an IPv4 CIDR block).</p>
            max_results (int, optional): <p>The maximum number of items to return.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.list_available_management_cidr_ranges_request.ListAvailableManagementCidrRangesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.list_available_management_cidr_ranges_result.ListAvailableManagementCidrRangesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.list_available_management_cidr_ranges

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.list_available_management_cidr_ranges.async_list_available_management_cidr_ranges(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_available_management_cidr_ranges

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_available_management_cidr_ranges.async_list_available_management_cidr_ranges(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAvailableManagementCidrRanges")
        )
        input_: capo_workspaces.types.list_available_management_cidr_ranges_request.ListAvailableManagementCidrRangesRequest = {
            "management_cidr_range_constraint": management_cidr_range_constraint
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

    async def list_supported_models(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        max_results: Optional["capo_workspaces.types.limit100.Limit100"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_workspaces.types.list_supported_models_result.ListSupportedModelsResult":
        """<p>Lists the models that you can add to your account's model list, sorted by model ID. This operation is paginated. To get the next page, pass the <code>NextToken</code> from the previous response.</p>

        Args:
            max_results (int, optional): <p>The maximum number of items to return. Valid range: 1–100.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Listing the models that Agentic WorkSpaces supports
            The following example lists the first two models that you can add to your account's model list. To get the next page, call ListSupportedModels again with the returned NextToken.

            >>> await client.list_supported_models(max_results=2)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.list_supported_models_request.ListSupportedModelsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.list_supported_models_result.ListSupportedModelsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.list_supported_models

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.list_supported_models.async_list_supported_models(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_supported_models

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_supported_models.async_list_supported_models(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSupportedModels")
        )
        input_: capo_workspaces.types.list_supported_models_request.ListSupportedModelsRequest = {}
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

    async def iter_list_supported_models(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        max_results: Optional["capo_workspaces.types.limit100.Limit100"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces.types.model_summary.ModelSummary]":
        _token = next_token
        while True:
            _response = await self.list_supported_models(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("model_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_workspace_enforced_policies(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        owner: Optional[
            "capo_workspaces.types.resource_owner_type.ResourceOwnerType"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit100.Limit100"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_workspaces.types.list_workspace_enforced_policies_result.ListWorkspaceEnforcedPoliciesResult":
        """<p>Lists the WorkSpace-enforced policies that you can use, including policies that Amazon owns. This operation is paginated. To get the next page, pass the <code>NextToken</code> from the previous response.</p>

        Args:
            owner (capo_workspaces.types.resource_owner_type.ResourceOwnerType, optional): <p>If you specify this field, the operation returns only policies with this owner: <code>SELF</code> or <code>AMAZON</code>. Omit it to return both.</p>
            max_results (int, optional): <p>The maximum number of items to return. Valid range: 1–100.</p>
            next_token (str, optional): <p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Listing your WorkSpace-enforced policies
            The following example lists the WorkSpace-enforced policies that you created.

            >>> await client.list_workspace_enforced_policies(owner='SELF', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.list_workspace_enforced_policies_request.ListWorkspaceEnforcedPoliciesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.list_workspace_enforced_policies_result.ListWorkspaceEnforcedPoliciesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.list_workspace_enforced_policies

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.list_workspace_enforced_policies.async_list_workspace_enforced_policies(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_workspace_enforced_policies

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.list_workspace_enforced_policies.async_list_workspace_enforced_policies(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListWorkspaceEnforcedPolicies")
        )
        input_: capo_workspaces.types.list_workspace_enforced_policies_request.ListWorkspaceEnforcedPoliciesRequest = {}
        if owner is not None:
            input_["owner"] = owner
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

    async def iter_list_workspace_enforced_policies(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        owner: Optional[
            "capo_workspaces.types.resource_owner_type.ResourceOwnerType"
        ] = None,
        max_results: Optional["capo_workspaces.types.limit100.Limit100"] = None,
        next_token: Optional[
            "capo_workspaces.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces.types.workspace_enforced_policy_list_summary.WorkspaceEnforcedPolicyListSummary]":
        _token = next_token
        while True:
            _response = await self.list_workspace_enforced_policies(
                config_overrides=config_overrides,
                owner=owner,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("policy_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def migrate_workspace(
        self,
        *,
        source_workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        bundle_id: "capo_workspaces.types.bundle_id.BundleId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.migrate_workspace_result.MigrateWorkspaceResult":
        r"""<p>Migrates a WorkSpace from one operating system or bundle type to another, while retaining the data on the user volume.</p> <p>The migration process recreates the WorkSpace by using a new root volume from the target bundle image and the user volume from the last available snapshot of the original WorkSpace. During migration, the original <code>D:\Users\%USERNAME%</code> user profile folder is renamed to <code>D:\Users\%USERNAME%MMddyyTHHmmss%.NotMigrated</code>. A new <code>D:\Users\%USERNAME%\</code> folder is generated by the new OS. Certain files in the old user profile are moved to the new user profile.</p> <p>For available migration scenarios, details about what happens during migration, and best practices, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/migrate-workspaces.html">Migrate a WorkSpace</a>.</p> <note> <p>If the source WorkSpace has nested virtualization enabled and the target bundle does not support nested virtualization, the migration fails.</p> </note>

        Args:
            source_workspace_id (str): <p>The identifier of the WorkSpace to migrate from.</p>
            bundle_id (str): <p>The identifier of the target bundle type to migrate the WorkSpace to.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_in_progress_exception.OperationInProgressException: <p>The properties of this WorkSpace are currently being modified. Try again in a moment.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.resource_unavailable_exception.ResourceUnavailableException: <p>The specified resource is not available.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.migrate_workspace_request.MigrateWorkspaceRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.migrate_workspace_result.MigrateWorkspaceResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.migrate_workspace

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.migrate_workspace.async_migrate_workspace(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.migrate_workspace

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.migrate_workspace.async_migrate_workspace(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("MigrateWorkspace")
        )
        input_: capo_workspaces.types.migrate_workspace_request.MigrateWorkspaceRequest = {
            "source_workspace_id": source_workspace_id,
            "bundle_id": bundle_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def modify_account(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        dedicated_tenancy_support: Optional[
            "capo_workspaces.types.dedicated_tenancy_support_enum.DedicatedTenancySupportEnum"
        ] = None,
        dedicated_tenancy_management_cidr_range: Optional[
            "capo_workspaces.types.dedicated_tenancy_management_cidr_range.DedicatedTenancyManagementCidrRange"
        ] = None,
    ) -> "capo_workspaces.types.modify_account_result.ModifyAccountResult":
        """<p>Modifies the configuration of Bring Your Own License (BYOL) for the specified account.</p>

        Args:
            dedicated_tenancy_support (capo_workspaces.types.dedicated_tenancy_support_enum.DedicatedTenancySupportEnum, optional): <p>The status of BYOL.</p>
            dedicated_tenancy_management_cidr_range (str, optional): <p>The IP address range, specified as an IPv4 CIDR block, for the management network interface. Specify an IP address range that is compatible with your network and in CIDR notation (that is, specify the range as an IPv4 CIDR block). The CIDR block size must be /16 (for example, 203.0.113.25/16). It must also be specified as available by the <code>ListAvailableManagementCidrRanges</code> operation.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.resource_unavailable_exception.ResourceUnavailableException: <p>The specified resource is not available.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.modify_account_request.ModifyAccountRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.modify_account_result.ModifyAccountResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.modify_account

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.modify_account.async_modify_account(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_account

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_account.async_modify_account(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ModifyAccount")
        )
        input_: capo_workspaces.types.modify_account_request.ModifyAccountRequest = {}
        if dedicated_tenancy_support is not None:
            input_["dedicated_tenancy_support"] = dedicated_tenancy_support
        if dedicated_tenancy_management_cidr_range is not None:
            input_["dedicated_tenancy_management_cidr_range"] = (
                dedicated_tenancy_management_cidr_range
            )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def modify_certificate_based_auth_properties(
        self,
        *,
        resource_id: "capo_workspaces.types.directory_id.DirectoryId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        certificate_based_auth_properties: Optional[
            "capo_workspaces.types.certificate_based_auth_properties.CertificateBasedAuthProperties"
        ] = None,
        properties_to_delete: Optional[
            "capo_workspaces.types.deletable_certificate_based_auth_properties_list.DeletableCertificateBasedAuthPropertiesList"
        ] = None,
    ) -> "capo_workspaces.types.modify_certificate_based_auth_properties_result.ModifyCertificateBasedAuthPropertiesResult":
        """<p>Modifies the properties of the certificate-based authentication you want to use with your WorkSpaces.</p>

        Args:
            resource_id (str): <p>The resource identifiers, in the form of directory IDs.</p>
            certificate_based_auth_properties (capo_workspaces.types.certificate_based_auth_properties.CertificateBasedAuthProperties, optional): <p>The properties of the certificate-based authentication.</p>
            properties_to_delete (list[capo_workspaces.types.deletable_certificate_based_auth_property.DeletableCertificateBasedAuthProperty], optional): <p>The properties of the certificate-based authentication you want to delete.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.modify_certificate_based_auth_properties_request.ModifyCertificateBasedAuthPropertiesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.modify_certificate_based_auth_properties_result.ModifyCertificateBasedAuthPropertiesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.modify_certificate_based_auth_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.modify_certificate_based_auth_properties.async_modify_certificate_based_auth_properties(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_certificate_based_auth_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_certificate_based_auth_properties.async_modify_certificate_based_auth_properties(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ModifyCertificateBasedAuthProperties")
        )
        input_: capo_workspaces.types.modify_certificate_based_auth_properties_request.ModifyCertificateBasedAuthPropertiesRequest = {
            "resource_id": resource_id
        }
        if certificate_based_auth_properties is not None:
            input_["certificate_based_auth_properties"] = (
                certificate_based_auth_properties
            )
        if properties_to_delete is not None:
            input_["properties_to_delete"] = properties_to_delete

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def modify_client_properties(
        self,
        *,
        resource_id: "capo_workspaces.types.non_empty_string.NonEmptyString",
        client_properties: "capo_workspaces.types.client_properties.ClientProperties",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.modify_client_properties_result.ModifyClientPropertiesResult":
        """<p>Modifies the properties of the specified Amazon WorkSpaces clients.</p>

        Args:
            resource_id (str): <p>The resource identifiers, in the form of directory IDs.</p>
            client_properties (capo_workspaces.types.client_properties.ClientProperties): <p>Information about the Amazon WorkSpaces client.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.modify_client_properties_request.ModifyClientPropertiesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.modify_client_properties_result.ModifyClientPropertiesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.modify_client_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.modify_client_properties.async_modify_client_properties(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_client_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_client_properties.async_modify_client_properties(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ModifyClientProperties")
        )
        input_: capo_workspaces.types.modify_client_properties_request.ModifyClientPropertiesRequest = {
            "resource_id": resource_id,
            "client_properties": client_properties,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def modify_endpoint_encryption_mode(
        self,
        *,
        directory_id: "capo_workspaces.types.directory_id.DirectoryId",
        endpoint_encryption_mode: "capo_workspaces.types.endpoint_encryption_mode.EndpointEncryptionMode",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.modify_endpoint_encryption_mode_response.ModifyEndpointEncryptionModeResponse":
        """<p>Modifies the endpoint encryption mode that allows you to configure the specified directory between Standard TLS and FIPS 140-2 validated mode. </p>

        Args:
            directory_id (str): <p> The identifier of the directory.</p>
            endpoint_encryption_mode (capo_workspaces.types.endpoint_encryption_mode.EndpointEncryptionMode): <p>The encryption mode used for endpoint connections when streaming to WorkSpaces Personal or WorkSpace Pools.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.modify_endpoint_encryption_mode_request.ModifyEndpointEncryptionModeRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.modify_endpoint_encryption_mode_response.ModifyEndpointEncryptionModeResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.modify_endpoint_encryption_mode

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.modify_endpoint_encryption_mode.async_modify_endpoint_encryption_mode(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_endpoint_encryption_mode

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_endpoint_encryption_mode.async_modify_endpoint_encryption_mode(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ModifyEndpointEncryptionMode")
        )
        input_: capo_workspaces.types.modify_endpoint_encryption_mode_request.ModifyEndpointEncryptionModeRequest = {
            "directory_id": directory_id,
            "endpoint_encryption_mode": endpoint_encryption_mode,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def modify_saml_properties(
        self,
        *,
        resource_id: "capo_workspaces.types.directory_id.DirectoryId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        saml_properties: Optional[
            "capo_workspaces.types.saml_properties.SamlProperties"
        ] = None,
        properties_to_delete: Optional[
            "capo_workspaces.types.deletable_saml_properties_list.DeletableSamlPropertiesList"
        ] = None,
    ) -> (
        "capo_workspaces.types.modify_saml_properties_result.ModifySamlPropertiesResult"
    ):
        """<p>Modifies multiple properties related to SAML 2.0 authentication, including the enablement status, user access URL, and relay state parameter name that are used for configuring federation with an SAML 2.0 identity provider.</p>

        Args:
            resource_id (str): <p>The directory identifier for which you want to configure SAML properties.</p>
            saml_properties (capo_workspaces.types.saml_properties.SamlProperties, optional): <p>The properties for configuring SAML 2.0 authentication.</p>
            properties_to_delete (list[capo_workspaces.types.deletable_saml_property.DeletableSamlProperty], optional): <p>The SAML properties to delete as part of your request.</p> <p>Specify one of the following options:</p> <ul> <li> <p> <code>SAML_PROPERTIES_USER_ACCESS_URL</code> to delete the user access URL.</p> </li> <li> <p> <code>SAML_PROPERTIES_RELAY_STATE_PARAMETER_NAME</code> to delete the relay state parameter name.</p> </li> </ul>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.modify_saml_properties_request.ModifySamlPropertiesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.modify_saml_properties_result.ModifySamlPropertiesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.modify_saml_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.modify_saml_properties.async_modify_saml_properties(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_saml_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_saml_properties.async_modify_saml_properties(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ModifySamlProperties")
        )
        input_: capo_workspaces.types.modify_saml_properties_request.ModifySamlPropertiesRequest = {
            "resource_id": resource_id
        }
        if saml_properties is not None:
            input_["saml_properties"] = saml_properties
        if properties_to_delete is not None:
            input_["properties_to_delete"] = properties_to_delete

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def modify_selfservice_permissions(
        self,
        *,
        resource_id: "capo_workspaces.types.directory_id.DirectoryId",
        selfservice_permissions: "capo_workspaces.types.selfservice_permissions.SelfservicePermissions",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.modify_selfservice_permissions_result.ModifySelfservicePermissionsResult":
        """<p>Modifies the self-service WorkSpace management capabilities for your users. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/enable-user-self-service-workspace-management.html">Enable Self-Service WorkSpace Management Capabilities for Your Users</a>.</p>

        Args:
            resource_id (str): <p>The identifier of the directory.</p>
            selfservice_permissions (capo_workspaces.types.selfservice_permissions.SelfservicePermissions): <p>The permissions to enable or disable self-service capabilities.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.modify_selfservice_permissions_request.ModifySelfservicePermissionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.modify_selfservice_permissions_result.ModifySelfservicePermissionsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.modify_selfservice_permissions

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.modify_selfservice_permissions.async_modify_selfservice_permissions(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_selfservice_permissions

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_selfservice_permissions.async_modify_selfservice_permissions(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ModifySelfservicePermissions")
        )
        input_: capo_workspaces.types.modify_selfservice_permissions_request.ModifySelfservicePermissionsRequest = {
            "resource_id": resource_id,
            "selfservice_permissions": selfservice_permissions,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def modify_streaming_properties(
        self,
        *,
        resource_id: "capo_workspaces.types.directory_id.DirectoryId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        streaming_properties: Optional[
            "capo_workspaces.types.streaming_properties.StreamingProperties"
        ] = None,
    ) -> "capo_workspaces.types.modify_streaming_properties_result.ModifyStreamingPropertiesResult":
        """<p>Modifies the specified streaming properties.</p>

        Args:
            resource_id (str): <p>The identifier of the resource.</p>
            streaming_properties (capo_workspaces.types.streaming_properties.StreamingProperties, optional): <p>The streaming properties to configure.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.modify_streaming_properties_request.ModifyStreamingPropertiesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.modify_streaming_properties_result.ModifyStreamingPropertiesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.modify_streaming_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.modify_streaming_properties.async_modify_streaming_properties(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_streaming_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_streaming_properties.async_modify_streaming_properties(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ModifyStreamingProperties")
        )
        input_: capo_workspaces.types.modify_streaming_properties_request.ModifyStreamingPropertiesRequest = {
            "resource_id": resource_id
        }
        if streaming_properties is not None:
            input_["streaming_properties"] = streaming_properties

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def modify_workspace_access_properties(
        self,
        *,
        resource_id: "capo_workspaces.types.directory_id.DirectoryId",
        workspace_access_properties: "capo_workspaces.types.workspace_access_properties.WorkspaceAccessProperties",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.modify_workspace_access_properties_result.ModifyWorkspaceAccessPropertiesResult":
        """<p>Specifies which devices and operating systems users can use to access their WorkSpaces. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/update-directory-details.html#control-device-access"> Control Device Access</a>.</p>

        Args:
            resource_id (str): <p>The identifier of the directory.</p>
            workspace_access_properties (capo_workspaces.types.workspace_access_properties.WorkspaceAccessProperties): <p>The device types and operating systems to enable or disable for access.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Two or more of the selected parameter values cannot be used together.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.modify_workspace_access_properties_request.ModifyWorkspaceAccessPropertiesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.modify_workspace_access_properties_result.ModifyWorkspaceAccessPropertiesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.modify_workspace_access_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.modify_workspace_access_properties.async_modify_workspace_access_properties(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_workspace_access_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_workspace_access_properties.async_modify_workspace_access_properties(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ModifyWorkspaceAccessProperties")
        )
        input_: capo_workspaces.types.modify_workspace_access_properties_request.ModifyWorkspaceAccessPropertiesRequest = {
            "resource_id": resource_id,
            "workspace_access_properties": workspace_access_properties,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def modify_workspace_creation_properties(
        self,
        *,
        resource_id: "capo_workspaces.types.directory_id.DirectoryId",
        workspace_creation_properties: "capo_workspaces.types.workspace_creation_properties.WorkspaceCreationProperties",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.modify_workspace_creation_properties_result.ModifyWorkspaceCreationPropertiesResult":
        """<p>Modify the default properties used to create WorkSpaces.</p>

        Args:
            resource_id (str): <p>The identifier of the directory.</p>
            workspace_creation_properties (capo_workspaces.types.workspace_creation_properties.WorkspaceCreationProperties): <p>The default properties for creating WorkSpaces.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.modify_workspace_creation_properties_request.ModifyWorkspaceCreationPropertiesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.modify_workspace_creation_properties_result.ModifyWorkspaceCreationPropertiesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.modify_workspace_creation_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.modify_workspace_creation_properties.async_modify_workspace_creation_properties(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_workspace_creation_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_workspace_creation_properties.async_modify_workspace_creation_properties(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ModifyWorkspaceCreationProperties")
        )
        input_: capo_workspaces.types.modify_workspace_creation_properties_request.ModifyWorkspaceCreationPropertiesRequest = {
            "resource_id": resource_id,
            "workspace_creation_properties": workspace_creation_properties,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def modify_workspace_iam_properties(
        self,
        *,
        resource_id: "capo_workspaces.types.workspace_iam_resource_id.WorkspaceIamResourceId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        workspace_iam_role_arn: Optional["capo_workspaces.types.arn.ARN"] = None,
        properties_to_delete: Optional[
            "capo_workspaces.types.deletable_iam_properties_list.DeletableIamPropertiesList"
        ] = None,
    ) -> "capo_workspaces.types.modify_workspace_iam_properties_result.ModifyWorkspaceIamPropertiesResult":
        """<p>Modifies the IAM role associated with a WorkSpace or with a WorkSpace directory.</p> <p>Specify the identifier of a WorkSpace to set the role for that WorkSpace, or the identifier of a directory to set the default role for the WorkSpaces in that directory. WorkSpaces that have a role of their own keep it; a WorkSpace that has no role of its own uses the default role of its directory.</p> <p>To remove a role instead of replacing it, specify <code>WORKSPACE_IAM_ROLE_ARN</code> in <code>PropertiesToDelete</code>.</p> <note> <p>Removing or replacing a role does not revoke credentials that a WorkSpace already obtained for it. Those credentials remain valid until they expire. To end them sooner, revoke the active sessions for the role in IAM.</p> <p>Revoking sessions affects every use of the role, not only the WorkSpaces that you changed. A WorkSpace that still uses the role obtains new credentials the next time it requests them.</p> </note>

        Args:
            resource_id (str): <p>The identifier of the WorkSpace or of the WorkSpace directory.</p>
            workspace_iam_role_arn (str, optional): <p>The ARN of the IAM role to associate. Omit this member when you are removing the role with <code>PropertiesToDelete</code>.</p>
            properties_to_delete (list[capo_workspaces.types.deletable_iam_property.DeletableIamProperty], optional): <p>The IAM properties to remove.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.modify_workspace_iam_properties_request.ModifyWorkspaceIamPropertiesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.modify_workspace_iam_properties_result.ModifyWorkspaceIamPropertiesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.modify_workspace_iam_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.modify_workspace_iam_properties.async_modify_workspace_iam_properties(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_workspace_iam_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_workspace_iam_properties.async_modify_workspace_iam_properties(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ModifyWorkspaceIamProperties")
        )
        input_: capo_workspaces.types.modify_workspace_iam_properties_request.ModifyWorkspaceIamPropertiesRequest = {
            "resource_id": resource_id
        }
        if workspace_iam_role_arn is not None:
            input_["workspace_iam_role_arn"] = workspace_iam_role_arn
        if properties_to_delete is not None:
            input_["properties_to_delete"] = properties_to_delete

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def modify_workspace_properties(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        workspace_properties: Optional[
            "capo_workspaces.types.workspace_properties.WorkspaceProperties"
        ] = None,
        data_replication: Optional[
            "capo_workspaces.types.data_replication.DataReplication"
        ] = None,
    ) -> "capo_workspaces.types.modify_workspace_properties_result.ModifyWorkspacePropertiesResult":
        """<p>Modifies the specified WorkSpace properties. For important information about how to modify the size of the root and user volumes, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/modify-workspaces.html"> Modify a WorkSpace</a>. </p> <note> <p>The <code>MANUAL</code> running mode value is only supported by Amazon WorkSpaces Core. Contact your account team to be allow-listed to use this value. For more information, see <a href="http://aws.amazon.com/workspaces/core/">Amazon WorkSpaces Core</a>.</p> </note>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>
            workspace_properties (capo_workspaces.types.workspace_properties.WorkspaceProperties, optional): <p>The properties of the WorkSpace.</p>
            data_replication (capo_workspaces.types.data_replication.DataReplication, optional): <p>Indicates the data replication status.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_in_progress_exception.OperationInProgressException: <p>The properties of this WorkSpace are currently being modified. Try again in a moment.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.resource_unavailable_exception.ResourceUnavailableException: <p>The specified resource is not available.</p>
            capo_workspaces.errors.unsupported_workspace_configuration_exception.UnsupportedWorkspaceConfigurationException: <p>The configuration of this WorkSpace is not supported for this operation. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/required-service-components.html">Required Configuration and Service Components for WorkSpaces </a>.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.modify_workspace_properties_request.ModifyWorkspacePropertiesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.modify_workspace_properties_result.ModifyWorkspacePropertiesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.modify_workspace_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.modify_workspace_properties.async_modify_workspace_properties(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_workspace_properties

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_workspace_properties.async_modify_workspace_properties(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ModifyWorkspaceProperties")
        )
        input_: capo_workspaces.types.modify_workspace_properties_request.ModifyWorkspacePropertiesRequest = {
            "workspace_id": workspace_id
        }
        if workspace_properties is not None:
            input_["workspace_properties"] = workspace_properties
        if data_replication is not None:
            input_["data_replication"] = data_replication

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def modify_workspace_state(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        workspace_state: "capo_workspaces.types.target_workspace_state.TargetWorkspaceState",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> (
        "capo_workspaces.types.modify_workspace_state_result.ModifyWorkspaceStateResult"
    ):
        """<p>Sets the state of the specified WorkSpace.</p> <p>To maintain a WorkSpace without being interrupted, set the WorkSpace state to <code>ADMIN_MAINTENANCE</code>. WorkSpaces in this state do not respond to requests to reboot, stop, start, rebuild, or restore. An AutoStop WorkSpace in this state is not stopped. Users cannot log into a WorkSpace in the <code>ADMIN_MAINTENANCE</code> state.</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>
            workspace_state (capo_workspaces.types.target_workspace_state.TargetWorkspaceState): <p>The WorkSpace state.</p>

        Raises:
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.modify_workspace_state_request.ModifyWorkspaceStateRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.modify_workspace_state_result.ModifyWorkspaceStateResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.modify_workspace_state

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.modify_workspace_state.async_modify_workspace_state(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_workspace_state

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.modify_workspace_state.async_modify_workspace_state(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ModifyWorkspaceState")
        )
        input_: capo_workspaces.types.modify_workspace_state_request.ModifyWorkspaceStateRequest = {
            "workspace_id": workspace_id,
            "workspace_state": workspace_state,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def reboot_workspaces(
        self,
        *,
        reboot_workspace_requests: "capo_workspaces.types.reboot_workspace_requests.RebootWorkspaceRequests",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.reboot_workspaces_result.RebootWorkspacesResult":
        """<p>Reboots the specified WorkSpaces.</p> <p>You cannot reboot a WorkSpace unless its state is <code>AVAILABLE</code>, <code>UNHEALTHY</code>, or <code>REBOOTING</code>. Reboot a WorkSpace in the <code>REBOOTING</code> state only if your WorkSpace has been stuck in the <code>REBOOTING</code> state for over 20 minutes.</p> <p>This operation is asynchronous and returns before the WorkSpaces have rebooted.</p>

        Args:
            reboot_workspace_requests (list[capo_workspaces.types.reboot_request.RebootRequest]): <p>The WorkSpaces to reboot. You can specify up to 25 WorkSpaces.</p>

        Raises:
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.reboot_workspaces_request.RebootWorkspacesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.reboot_workspaces_result.RebootWorkspacesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.reboot_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.reboot_workspaces.async_reboot_workspaces(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.reboot_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.reboot_workspaces.async_reboot_workspaces(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RebootWorkspaces")
        )
        input_: capo_workspaces.types.reboot_workspaces_request.RebootWorkspacesRequest = {
            "reboot_workspace_requests": reboot_workspace_requests
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def rebuild_workspaces(
        self,
        *,
        rebuild_workspace_requests: "capo_workspaces.types.rebuild_workspace_requests.RebuildWorkspaceRequests",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.rebuild_workspaces_result.RebuildWorkspacesResult":
        """<p>Rebuilds the specified WorkSpace.</p> <p>You cannot rebuild a WorkSpace unless its state is <code>AVAILABLE</code>, <code>ERROR</code>, <code>UNHEALTHY</code>, <code>STOPPED</code>, or <code>REBOOTING</code>.</p> <p>Rebuilding a WorkSpace is a potentially destructive action that can result in the loss of data. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/reset-workspace.html">Rebuild a WorkSpace</a>.</p> <p>This operation is asynchronous and returns before the WorkSpaces have been completely rebuilt.</p>

        Args:
            rebuild_workspace_requests (list[capo_workspaces.types.rebuild_request.RebuildRequest]): <p>The WorkSpace to rebuild. You can specify a single WorkSpace.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.rebuild_workspaces_request.RebuildWorkspacesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.rebuild_workspaces_result.RebuildWorkspacesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.rebuild_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.rebuild_workspaces.async_rebuild_workspaces(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.rebuild_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.rebuild_workspaces.async_rebuild_workspaces(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RebuildWorkspaces")
        )
        input_: capo_workspaces.types.rebuild_workspaces_request.RebuildWorkspacesRequest = {
            "rebuild_workspace_requests": rebuild_workspace_requests
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def register_workspace_directory(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        directory_id: Optional["capo_workspaces.types.directory_id.DirectoryId"] = None,
        subnet_ids: Optional["capo_workspaces.types.subnet_ids.SubnetIds"] = None,
        enable_self_service: Optional[
            "capo_workspaces.types.boolean_object.BooleanObject"
        ] = None,
        tenancy: Optional["capo_workspaces.types.tenancy.Tenancy"] = None,
        tags: Optional["capo_workspaces.types.tag_list.TagList"] = None,
        workspace_directory_name: Optional[
            "capo_workspaces.types.workspace_directory_name.WorkspaceDirectoryName"
        ] = None,
        workspace_directory_description: Optional[
            "capo_workspaces.types.workspace_directory_description.WorkspaceDirectoryDescription"
        ] = None,
        user_identity_type: Optional[
            "capo_workspaces.types.user_identity_type.UserIdentityType"
        ] = None,
        workspace_os_user_mode: Optional[
            "capo_workspaces.types.workspace_os_user_mode.WorkspaceOSUserMode"
        ] = None,
        idc_instance_arn: Optional["capo_workspaces.types.arn.ARN"] = None,
        microsoft_entra_config: Optional[
            "capo_workspaces.types.microsoft_entra_config.MicrosoftEntraConfig"
        ] = None,
        workspace_type: Optional[
            "capo_workspaces.types.workspace_type.WorkspaceType"
        ] = None,
        active_directory_config: Optional[
            "capo_workspaces.types.active_directory_config.ActiveDirectoryConfig"
        ] = None,
    ) -> "capo_workspaces.types.register_workspace_directory_result.RegisterWorkspaceDirectoryResult":
        """<p>Registers the specified directory. This operation is asynchronous and returns before the WorkSpace directory is registered. If this is the first time you are registering a directory, you will need to create the workspaces_DefaultRole role before you can register a directory. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/workspaces-access-control.html#create-default-role"> Creating the workspaces_DefaultRole Role</a>.</p>

        Args:
            directory_id (str, optional): <p>The identifier of the directory. You cannot register a directory if it does not have a status of Active. If the directory does not have a status of Active, you will receive an InvalidResourceStateException error. If you have already registered the maximum number of directories that you can register with Amazon WorkSpaces, you will receive a ResourceLimitExceededException error. Deregister directories that you are not using for WorkSpaces, and try again.</p>
            subnet_ids (list[str], optional): <p>The identifiers of the subnets for your virtual private cloud (VPC). Make sure that the subnets are in supported Availability Zones. The subnets must also be in separate Availability Zones. If these conditions are not met, you will receive an OperationNotSupportedException error.</p>
            enable_self_service (bool, optional): <p>Indicates whether self-service capabilities are enabled or disabled.</p>
            tenancy (capo_workspaces.types.tenancy.Tenancy, optional): <p>Indicates whether your WorkSpace directory is dedicated or shared. To use Bring Your Own License (BYOL) images, this value must be set to <code>DEDICATED</code> and your Amazon Web Services account must be enabled for BYOL. If your account has not been enabled for BYOL, you will receive an InvalidParameterValuesException error. For more information about BYOL images, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/byol-windows-images.html">Bring Your Own Windows Desktop Images</a>.</p>
            tags (list[capo_workspaces.types.tag.Tag], optional): <p>The tags associated with the directory.</p>
            workspace_directory_name (str, optional): <p>The name of the directory to register.</p>
            workspace_directory_description (str, optional): <p>Description of the directory to register.</p>
            user_identity_type (capo_workspaces.types.user_identity_type.UserIdentityType, optional): <p>The type of identity management the user is using.</p>
            workspace_os_user_mode (capo_workspaces.types.workspace_os_user_mode.WorkspaceOSUserMode, optional): <p>Indicates how users are set up on the WorkSpace operating system. To use local users with an AWS IAM Identity Center directory, specify <code>LOCAL_USER</code>.</p>
            idc_instance_arn (str, optional): <p>The Amazon Resource Name (ARN) of the identity center instance.</p>
            microsoft_entra_config (capo_workspaces.types.microsoft_entra_config.MicrosoftEntraConfig, optional): <p>The details about Microsoft Entra config.</p>
            workspace_type (capo_workspaces.types.workspace_type.WorkspaceType, optional): <p>Indicates whether the directory's WorkSpace type is personal or pools.</p>
            active_directory_config (capo_workspaces.types.active_directory_config.ActiveDirectoryConfig, optional): <p>The active directory config of the directory.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.unsupported_network_configuration_exception.UnsupportedNetworkConfigurationException: <p>The configuration of this network is not supported for this operation, or your network configuration conflicts with the Amazon WorkSpaces management network IP range. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/amazon-workspaces-vpc.html"> Configure a VPC for Amazon WorkSpaces</a>.</p>
            capo_workspaces.errors.workspaces_default_role_not_found_exception.WorkspacesDefaultRoleNotFoundException: <p>The workspaces_DefaultRole role could not be found. If this is the first time you are registering a directory, you will need to create the workspaces_DefaultRole role before you can register a directory. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/workspaces-access-control.html#create-default-role">Creating the workspaces_DefaultRole Role</a>.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.register_workspace_directory_request.RegisterWorkspaceDirectoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.register_workspace_directory_result.RegisterWorkspaceDirectoryResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.register_workspace_directory

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.register_workspace_directory.async_register_workspace_directory(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.register_workspace_directory

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.register_workspace_directory.async_register_workspace_directory(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RegisterWorkspaceDirectory")
        )
        input_: capo_workspaces.types.register_workspace_directory_request.RegisterWorkspaceDirectoryRequest = {}
        if directory_id is not None:
            input_["directory_id"] = directory_id
        if subnet_ids is not None:
            input_["subnet_ids"] = subnet_ids
        if enable_self_service is not None:
            input_["enable_self_service"] = enable_self_service
        if tenancy is not None:
            input_["tenancy"] = tenancy
        if tags is not None:
            input_["tags"] = tags
        if workspace_directory_name is not None:
            input_["workspace_directory_name"] = workspace_directory_name
        if workspace_directory_description is not None:
            input_["workspace_directory_description"] = workspace_directory_description
        if user_identity_type is not None:
            input_["user_identity_type"] = user_identity_type
        if workspace_os_user_mode is not None:
            input_["workspace_os_user_mode"] = workspace_os_user_mode
        if idc_instance_arn is not None:
            input_["idc_instance_arn"] = idc_instance_arn
        if microsoft_entra_config is not None:
            input_["microsoft_entra_config"] = microsoft_entra_config
        if workspace_type is not None:
            input_["workspace_type"] = workspace_type
        if active_directory_config is not None:
            input_["active_directory_config"] = active_directory_config

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def reject_account_link_invitation(
        self,
        *,
        link_id: "capo_workspaces.types.link_id.LinkId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        client_token: Optional["capo_workspaces.types.client_token.ClientToken"] = None,
    ) -> "capo_workspaces.types.reject_account_link_invitation_result.RejectAccountLinkInvitationResult":
        """<p>Rejects the account link invitation.</p>

        Args:
            link_id (str): <p>The identifier of the account link</p>
            client_token (str, optional): <p>The client token of the account link invitation to reject.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.internal_server_exception.InternalServerException: <p>An unexpected server error occurred. Retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.reject_account_link_invitation_request.RejectAccountLinkInvitationRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.reject_account_link_invitation_result.RejectAccountLinkInvitationResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.reject_account_link_invitation

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.reject_account_link_invitation.async_reject_account_link_invitation(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.reject_account_link_invitation

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.reject_account_link_invitation.async_reject_account_link_invitation(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RejectAccountLinkInvitation")
        )
        input_: capo_workspaces.types.reject_account_link_invitation_request.RejectAccountLinkInvitationRequest = {
            "link_id": link_id
        }
        if client_token is not None:
            input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def restore_workspace(
        self,
        *,
        workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        selected_snapshot_timestamp: Optional[
            "capo_workspaces.types.timestamp.Timestamp"
        ] = None,
    ) -> "capo_workspaces.types.restore_workspace_result.RestoreWorkspaceResult":
        """<p>Restores the specified WorkSpace to its last known healthy state.</p> <p>You cannot restore a WorkSpace unless its state is <code> AVAILABLE</code>, <code>ERROR</code>, <code>UNHEALTHY</code>, or <code>STOPPED</code>.</p> <p>Restoring a WorkSpace is a potentially destructive action that can result in the loss of data. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/restore-workspace.html">Restore a WorkSpace</a>.</p> <p>This operation is asynchronous and returns before the WorkSpace is completely restored.</p>

        Args:
            workspace_id (str): <p>The identifier of the WorkSpace.</p>
            selected_snapshot_timestamp (datetime.datetime, optional): <p>The time of the snapshot to restore the WorkSpace from. Use a <code>SnapshotTime</code> value from <code>RestoreSnapshots</code> in the <code>DescribeWorkspaceSnapshots</code> response. If you don't specify a time, WorkSpaces restores the WorkSpace to its last known healthy state.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.restore_workspace_request.RestoreWorkspaceRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.restore_workspace_result.RestoreWorkspaceResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.restore_workspace

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.restore_workspace.async_restore_workspace(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.restore_workspace

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.restore_workspace.async_restore_workspace(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RestoreWorkspace")
        )
        input_: capo_workspaces.types.restore_workspace_request.RestoreWorkspaceRequest = {
            "workspace_id": workspace_id
        }
        if selected_snapshot_timestamp is not None:
            input_["selected_snapshot_timestamp"] = selected_snapshot_timestamp

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def revoke_ip_rules(
        self,
        *,
        group_id: "capo_workspaces.types.ip_group_id.IpGroupId",
        user_rules: "capo_workspaces.types.ip_revoked_rule_list.IpRevokedRuleList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.revoke_ip_rules_result.RevokeIpRulesResult":
        """<p>Removes one or more rules from the specified IP access control group.</p>

        Args:
            group_id (str): <p>The identifier of the group.</p>
            user_rules (list[str]): <p>The rules to remove from the group.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.revoke_ip_rules_request.RevokeIpRulesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.revoke_ip_rules_result.RevokeIpRulesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.revoke_ip_rules

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.revoke_ip_rules.async_revoke_ip_rules(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.revoke_ip_rules

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.revoke_ip_rules.async_revoke_ip_rules(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RevokeIpRules")
        )
        input_: capo_workspaces.types.revoke_ip_rules_request.RevokeIpRulesRequest = {
            "group_id": group_id,
            "user_rules": user_rules,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_agentic_account_setup(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        client_token: Optional[
            "capo_workspaces.types.idempotency_token.IdempotencyToken"
        ] = None,
    ) -> "capo_workspaces.types.start_agentic_account_setup_result.StartAgenticAccountSetupResult":
        """<p>Starts setting up Agentic WorkSpaces for your account in the current Region. Setup is asynchronous. To track its progress, call <code>GetAgenticAccountSetup</code>. If setup fails, this operation doesn't return an error. Instead, <code>GetAgenticAccountSetup</code> returns the <code>SETUP_FAILED</code> status.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to make the request idempotent. A new token starts setup only when the status is <code>NOT_SET_UP</code> or <code>SETUP_FAILED</code>; otherwise the current setup is returned.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Setting up an account for Agentic WorkSpaces
            The following example starts agentic setup for the calling account. Setup runs asynchronously. To track its progress, call GetAgenticAccountSetup.

            >>> await client.start_agentic_account_setup(client_token='a1b2c3d4-5678-90ab-cdef-EXAMPLE11111')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.start_agentic_account_setup_request.StartAgenticAccountSetupRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.start_agentic_account_setup_result.StartAgenticAccountSetupResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.start_agentic_account_setup

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.start_agentic_account_setup.async_start_agentic_account_setup(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.start_agentic_account_setup

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.start_agentic_account_setup.async_start_agentic_account_setup(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartAgenticAccountSetup")
        )
        input_: capo_workspaces.types.start_agentic_account_setup_request.StartAgenticAccountSetupRequest = {}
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

    async def start_workspaces(
        self,
        *,
        start_workspace_requests: "capo_workspaces.types.start_workspace_requests.StartWorkspaceRequests",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.start_workspaces_result.StartWorkspacesResult":
        """<p>Starts the specified WorkSpaces.</p> <p>You cannot start a WorkSpace unless it has a running mode of <code>AutoStop</code> or <code>Manual</code> and a state of <code>STOPPED</code>.</p>

        Args:
            start_workspace_requests (list[capo_workspaces.types.start_request.StartRequest]): <p>The WorkSpaces to start. You can specify up to 25 WorkSpaces.</p>

        Raises:
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.start_workspaces_request.StartWorkspacesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.start_workspaces_result.StartWorkspacesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.start_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.start_workspaces.async_start_workspaces(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.start_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.start_workspaces.async_start_workspaces(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartWorkspaces")
        )
        input_: capo_workspaces.types.start_workspaces_request.StartWorkspacesRequest = {
            "start_workspace_requests": start_workspace_requests
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_workspaces_pool(
        self,
        *,
        pool_id: "capo_workspaces.types.workspaces_pool_id.WorkspacesPoolId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.start_workspaces_pool_result.StartWorkspacesPoolResult":
        """<note> <p>End of support notice: On December 31, 2027, Amazon Web Services will end support for Amazon WorkSpaces Pools. After December 31, 2027, you will no longer be able to access the Amazon WorkSpaces Pools console or Amazon WorkSpaces Pools resources. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/wsp-pools-end-of-support.html">Amazon WorkSpaces Pools end of support</a>. </p> </note> <p>Starts the specified pool.</p> <p>You cannot start a pool unless it has a running mode of <code>AutoStop</code> and a state of <code>STOPPED</code>.</p>

        Args:
            pool_id (str): <p>The identifier of the pool.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_in_progress_exception.OperationInProgressException: <p>The properties of this WorkSpace are currently being modified. Try again in a moment.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.start_workspaces_pool_request.StartWorkspacesPoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.start_workspaces_pool_result.StartWorkspacesPoolResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.start_workspaces_pool

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.start_workspaces_pool.async_start_workspaces_pool(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.start_workspaces_pool

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.start_workspaces_pool.async_start_workspaces_pool(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartWorkspacesPool")
        )
        input_: capo_workspaces.types.start_workspaces_pool_request.StartWorkspacesPoolRequest = {
            "pool_id": pool_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_workspaces(
        self,
        *,
        stop_workspace_requests: "capo_workspaces.types.stop_workspace_requests.StopWorkspaceRequests",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.stop_workspaces_result.StopWorkspacesResult":
        """<p>Stops the specified WorkSpaces.</p> <p>You cannot stop a WorkSpace unless it has a running mode of <code>AutoStop</code> or <code>Manual</code> and a state of <code>AVAILABLE</code>, <code>IMPAIRED</code>, <code>UNHEALTHY</code>, or <code>ERROR</code>.</p>

        Args:
            stop_workspace_requests (list[capo_workspaces.types.stop_request.StopRequest]): <p>The WorkSpaces to stop. You can specify up to 25 WorkSpaces.</p>

        Raises:
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.stop_workspaces_request.StopWorkspacesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.stop_workspaces_result.StopWorkspacesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.stop_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.stop_workspaces.async_stop_workspaces(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.stop_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.stop_workspaces.async_stop_workspaces(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopWorkspaces")
        )
        input_: capo_workspaces.types.stop_workspaces_request.StopWorkspacesRequest = {
            "stop_workspace_requests": stop_workspace_requests
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_workspaces_pool(
        self,
        *,
        pool_id: "capo_workspaces.types.workspaces_pool_id.WorkspacesPoolId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.stop_workspaces_pool_result.StopWorkspacesPoolResult":
        """<note> <p>End of support notice: On December 31, 2027, Amazon Web Services will end support for Amazon WorkSpaces Pools. After December 31, 2027, you will no longer be able to access the Amazon WorkSpaces Pools console or Amazon WorkSpaces Pools resources. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/wsp-pools-end-of-support.html">Amazon WorkSpaces Pools end of support</a>. </p> </note> <p>Stops the specified pool.</p> <p>You cannot stop a WorkSpace pool unless it has a running mode of <code>AutoStop</code> and a state of <code>AVAILABLE</code>, <code>IMPAIRED</code>, <code>UNHEALTHY</code>, or <code>ERROR</code>.</p>

        Args:
            pool_id (str): <p>The identifier of the pool.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_in_progress_exception.OperationInProgressException: <p>The properties of this WorkSpace are currently being modified. Try again in a moment.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.stop_workspaces_pool_request.StopWorkspacesPoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.stop_workspaces_pool_result.StopWorkspacesPoolResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.stop_workspaces_pool

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.stop_workspaces_pool.async_stop_workspaces_pool(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.stop_workspaces_pool

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.stop_workspaces_pool.async_stop_workspaces_pool(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopWorkspacesPool")
        )
        input_: capo_workspaces.types.stop_workspaces_pool_request.StopWorkspacesPoolRequest = {
            "pool_id": pool_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def terminate_workspaces(
        self,
        *,
        terminate_workspace_requests: "capo_workspaces.types.terminate_workspace_requests.TerminateWorkspaceRequests",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.terminate_workspaces_result.TerminateWorkspacesResult":
        """<p>Terminates the specified WorkSpaces.</p> <important> <p>Terminating a WorkSpace is a permanent action and cannot be undone. The user's data is destroyed. If you need to archive any user data, contact Amazon Web Services Support before terminating the WorkSpace.</p> </important> <p>You can terminate a WorkSpace that is in any state except <code>SUSPENDED</code>.</p> <p>This operation is asynchronous and returns before the WorkSpaces have been completely terminated. After a WorkSpace is terminated, the <code>TERMINATED</code> state is returned only briefly before the WorkSpace directory metadata is cleaned up, so this state is rarely returned. To confirm that a WorkSpace is terminated, check for the WorkSpace ID by using <a href="https://docs.aws.amazon.com/workspaces/latest/api/API_DescribeWorkspaces.html"> DescribeWorkSpaces</a>. If the WorkSpace ID isn't returned, then the WorkSpace has been successfully terminated.</p> <note> <p>Simple AD and AD Connector are made available to you free of charge to use with WorkSpaces. If there are no WorkSpaces being used with your Simple AD or AD Connector directory for 30 consecutive days, this directory will be automatically deregistered for use with Amazon WorkSpaces, and you will be charged for this directory as per the <a href="http://aws.amazon.com/directoryservice/pricing/">Directory Service pricing terms</a>.</p> <p>To delete empty directories, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/delete-workspaces-directory.html"> Delete the Directory for Your WorkSpaces</a>. If you delete your Simple AD or AD Connector directory, you can always create a new one when you want to start using WorkSpaces again.</p> </note>

        Args:
            terminate_workspace_requests (list[capo_workspaces.types.terminate_request.TerminateRequest]): <p>The WorkSpaces to terminate. You can specify up to 25 WorkSpaces.</p>

        Raises:
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.terminate_workspaces_request.TerminateWorkspacesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.terminate_workspaces_result.TerminateWorkspacesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.terminate_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.terminate_workspaces.async_terminate_workspaces(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.terminate_workspaces

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.terminate_workspaces.async_terminate_workspaces(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TerminateWorkspaces")
        )
        input_: capo_workspaces.types.terminate_workspaces_request.TerminateWorkspacesRequest = {
            "terminate_workspace_requests": terminate_workspace_requests
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def terminate_workspaces_pool(
        self,
        *,
        pool_id: "capo_workspaces.types.workspaces_pool_id.WorkspacesPoolId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.terminate_workspaces_pool_result.TerminateWorkspacesPoolResult":
        """<note> <p>End of support notice: On December 31, 2027, Amazon Web Services will end support for Amazon WorkSpaces Pools. After December 31, 2027, you will no longer be able to access the Amazon WorkSpaces Pools console or Amazon WorkSpaces Pools resources. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/wsp-pools-end-of-support.html">Amazon WorkSpaces Pools end of support</a>. </p> </note> <p>Terminates the specified pool.</p>

        Args:
            pool_id (str): <p>The identifier of the pool.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_in_progress_exception.OperationInProgressException: <p>The properties of this WorkSpace are currently being modified. Try again in a moment.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.terminate_workspaces_pool_request.TerminateWorkspacesPoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.terminate_workspaces_pool_result.TerminateWorkspacesPoolResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.terminate_workspaces_pool

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.terminate_workspaces_pool.async_terminate_workspaces_pool(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.terminate_workspaces_pool

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.terminate_workspaces_pool.async_terminate_workspaces_pool(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TerminateWorkspacesPool")
        )
        input_: capo_workspaces.types.terminate_workspaces_pool_request.TerminateWorkspacesPoolRequest = {
            "pool_id": pool_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def terminate_workspaces_pool_session(
        self,
        *,
        session_id: "capo_workspaces.types.amazon_uuid.AmazonUuid",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.terminate_workspaces_pool_session_result.TerminateWorkspacesPoolSessionResult":
        """<note> <p>End of support notice: On December 31, 2027, Amazon Web Services will end support for Amazon WorkSpaces Pools. After December 31, 2027, you will no longer be able to access the Amazon WorkSpaces Pools console or Amazon WorkSpaces Pools resources. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/wsp-pools-end-of-support.html">Amazon WorkSpaces Pools end of support</a>. </p> </note> <p>Terminates the pool session.</p>

        Args:
            session_id (str): <p>The identifier of the pool session.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_in_progress_exception.OperationInProgressException: <p>The properties of this WorkSpace are currently being modified. Try again in a moment.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.terminate_workspaces_pool_session_request.TerminateWorkspacesPoolSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.terminate_workspaces_pool_session_result.TerminateWorkspacesPoolSessionResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.terminate_workspaces_pool_session

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.terminate_workspaces_pool_session.async_terminate_workspaces_pool_session(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.terminate_workspaces_pool_session

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.terminate_workspaces_pool_session.async_terminate_workspaces_pool_session(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TerminateWorkspacesPoolSession")
        )
        input_: capo_workspaces.types.terminate_workspaces_pool_session_request.TerminateWorkspacesPoolSessionRequest = {
            "session_id": session_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_agentic_connector_activation_status(
        self,
        *,
        agentic_connector_id: "capo_workspaces.types.agentic_connector_id.AgenticConnectorId",
        activation_status: "capo_workspaces.types.agentic_connector_target_activation_status.AgenticConnectorTargetActivationStatus",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.update_agentic_connector_activation_status_result.UpdateAgenticConnectorActivationStatusResult":
        """<p>Activates or deactivates an agentic connector for your account. Your account setup must be <code>READY</code> first. The change is asynchronous. To track it, check the connector's <code>ActivationStatus</code>. You can repeat the same change safely. An account can have up to 25 activated connectors. If activating a connector would exceed this limit, the operation returns <code>ServiceQuotaExceededException</code>.</p>

        Args:
            agentic_connector_id (str): <p>The identifier of the connector.</p>
            activation_status (capo_workspaces.types.agentic_connector_target_activation_status.AgenticConnectorTargetActivationStatus): <p>The activation status to set:</p> <ul> <li> <p> <code>ACTIVATED</code> – You activated the connector.</p> </li> <li> <p> <code>DEACTIVATED</code> – You deactivated the connector.</p> </li> </ul>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Request a quota increase or reduce the number of resources in your request.</p>
            capo_workspaces.errors.throttling_exception.ThrottlingException: <p>The request was throttled. Retry the request with exponential backoff.</p>
            capo_workspaces.errors.validation_exception.ValidationException: <p>Your request failed validation. Check the error message for the parameter that isn't valid.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Example – Activating a connector
            The following example activates a connector so that it can be associated with WorkSpaces and persona configurations.

            >>> await client.update_agentic_connector_activation_status(agentic_connector_id='wsacn-github', activation_status='ACTIVATED')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.update_agentic_connector_activation_status_request.UpdateAgenticConnectorActivationStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.update_agentic_connector_activation_status_result.UpdateAgenticConnectorActivationStatusResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.update_agentic_connector_activation_status

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.update_agentic_connector_activation_status.async_update_agentic_connector_activation_status(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.update_agentic_connector_activation_status

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.update_agentic_connector_activation_status.async_update_agentic_connector_activation_status(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAgenticConnectorActivationStatus")
        )
        input_: capo_workspaces.types.update_agentic_connector_activation_status_request.UpdateAgenticConnectorActivationStatusRequest = {
            "agentic_connector_id": agentic_connector_id,
            "activation_status": activation_status,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_connect_client_add_in(
        self,
        *,
        add_in_id: "capo_workspaces.types.amazon_uuid.AmazonUuid",
        resource_id: "capo_workspaces.types.directory_id.DirectoryId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        name: Optional["capo_workspaces.types.add_in_name.AddInName"] = None,
        url: Optional["capo_workspaces.types.add_in_url.AddInUrl"] = None,
    ) -> "capo_workspaces.types.update_connect_client_add_in_result.UpdateConnectClientAddInResult":
        """<p>Updates a Connect Customer client add-in. Use this action to update the name and endpoint URL of a Connect Customer client add-in.</p>

        Args:
            add_in_id (str): <p>The identifier of the client add-in to update.</p>
            resource_id (str): <p>The directory identifier for which the client add-in is configured.</p>
            name (str, optional): <p>The name of the client add-in.</p>
            url (str, optional): <p>The endpoint URL of the Connect Customer client add-in.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.update_connect_client_add_in_request.UpdateConnectClientAddInRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.update_connect_client_add_in_result.UpdateConnectClientAddInResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.update_connect_client_add_in

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.update_connect_client_add_in.async_update_connect_client_add_in(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.update_connect_client_add_in

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.update_connect_client_add_in.async_update_connect_client_add_in(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateConnectClientAddIn")
        )
        input_: capo_workspaces.types.update_connect_client_add_in_request.UpdateConnectClientAddInRequest = {
            "add_in_id": add_in_id,
            "resource_id": resource_id,
        }
        if name is not None:
            input_["name"] = name
        if url is not None:
            input_["url"] = url

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_connection_alias_permission(
        self,
        *,
        alias_id: "capo_workspaces.types.connection_alias_id.ConnectionAliasId",
        connection_alias_permission: "capo_workspaces.types.connection_alias_permission.ConnectionAliasPermission",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.update_connection_alias_permission_result.UpdateConnectionAliasPermissionResult":
        """<p>Shares or unshares a connection alias with one account by specifying whether that account has permission to associate the connection alias with a directory. If the association permission is granted, the connection alias is shared with that account. If the association permission is revoked, the connection alias is unshared with the account. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/cross-region-redirection.html"> Cross-Region Redirection for Amazon WorkSpaces</a>.</p> <note> <ul> <li> <p>Before performing this operation, call <a href="https://docs.aws.amazon.com/workspaces/latest/api/API_DescribeConnectionAliases.html"> DescribeConnectionAliases</a> to make sure that the current state of the connection alias is <code>CREATED</code>.</p> </li> <li> <p>To delete a connection alias that has been shared, the shared account must first disassociate the connection alias from any directories it has been associated with. Then you must unshare the connection alias from the account it has been shared with. You can delete a connection alias only after it is no longer shared with any accounts or associated with any directories.</p> </li> </ul> </note>

        Args:
            alias_id (str): <p>The identifier of the connection alias that you want to update permissions for.</p>
            connection_alias_permission (capo_workspaces.types.connection_alias_permission.ConnectionAliasPermission): <p>Indicates whether to share or unshare the connection alias with the specified Amazon Web Services account.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_associated_exception.ResourceAssociatedException: <p>The resource is associated with a directory.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.update_connection_alias_permission_request.UpdateConnectionAliasPermissionRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.update_connection_alias_permission_result.UpdateConnectionAliasPermissionResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.update_connection_alias_permission

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.update_connection_alias_permission.async_update_connection_alias_permission(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.update_connection_alias_permission

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.update_connection_alias_permission.async_update_connection_alias_permission(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateConnectionAliasPermission")
        )
        input_: capo_workspaces.types.update_connection_alias_permission_request.UpdateConnectionAliasPermissionRequest = {
            "alias_id": alias_id,
            "connection_alias_permission": connection_alias_permission,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_rules_of_ip_group(
        self,
        *,
        group_id: "capo_workspaces.types.ip_group_id.IpGroupId",
        user_rules: "capo_workspaces.types.ip_rule_list.IpRuleList",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.update_rules_of_ip_group_result.UpdateRulesOfIpGroupResult":
        """<p>Replaces the current rules of the specified IP access control group with the specified rules.</p>

        Args:
            group_id (str): <p>The identifier of the group.</p>
            user_rules (list[capo_workspaces.types.ip_rule_item.IpRuleItem]): <p>One or more rules.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.update_rules_of_ip_group_request.UpdateRulesOfIpGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.update_rules_of_ip_group_result.UpdateRulesOfIpGroupResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.update_rules_of_ip_group

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.update_rules_of_ip_group.async_update_rules_of_ip_group(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.update_rules_of_ip_group

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.update_rules_of_ip_group.async_update_rules_of_ip_group(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateRulesOfIpGroup")
        )
        input_: capo_workspaces.types.update_rules_of_ip_group_request.UpdateRulesOfIpGroupRequest = {
            "group_id": group_id,
            "user_rules": user_rules,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_workspace_bundle(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        bundle_id: Optional["capo_workspaces.types.bundle_id.BundleId"] = None,
        image_id: Optional[
            "capo_workspaces.types.workspace_image_id.WorkspaceImageId"
        ] = None,
    ) -> "capo_workspaces.types.update_workspace_bundle_result.UpdateWorkspaceBundleResult":
        """<p>Updates a WorkSpace bundle with a new image. For more information about updating WorkSpace bundles, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/update-custom-bundle.html"> Update a Custom WorkSpaces Bundle</a>.</p> <important> <p>Existing WorkSpaces aren't automatically updated when you update the bundle that they're based on. To update existing WorkSpaces that are based on a bundle that you've updated, you must either rebuild the WorkSpaces or delete and recreate them.</p> </important>

        Args:
            bundle_id (str, optional): <p>The identifier of the bundle.</p>
            image_id (str, optional): <p>The identifier of the image.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.resource_unavailable_exception.ResourceUnavailableException: <p>The specified resource is not available.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.update_workspace_bundle_request.UpdateWorkspaceBundleRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.update_workspace_bundle_result.UpdateWorkspaceBundleResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.update_workspace_bundle

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.update_workspace_bundle.async_update_workspace_bundle(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.update_workspace_bundle

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.update_workspace_bundle.async_update_workspace_bundle(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateWorkspaceBundle")
        )
        input_: capo_workspaces.types.update_workspace_bundle_request.UpdateWorkspaceBundleRequest = {}
        if bundle_id is not None:
            input_["bundle_id"] = bundle_id
        if image_id is not None:
            input_["image_id"] = image_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_workspace_image_permission(
        self,
        *,
        image_id: "capo_workspaces.types.workspace_image_id.WorkspaceImageId",
        allow_copy_image: "capo_workspaces.types.boolean_object.BooleanObject",
        shared_account_id: "capo_workspaces.types.aws_account.AwsAccount",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
    ) -> "capo_workspaces.types.update_workspace_image_permission_result.UpdateWorkspaceImagePermissionResult":
        """<p>Shares or unshares an image with one account in the same Amazon Web Services Region by specifying whether that account has permission to copy the image. If the copy image permission is granted, the image is shared with that account. If the copy image permission is revoked, the image is unshared with the account.</p> <p>After an image has been shared, the recipient account can copy the image to other Regions as needed.</p> <p>In the China (Ningxia) Region, you can copy images only within the same Region.</p> <p>In Amazon Web Services GovCloud (US), to copy images to and from other Regions, contact Amazon Web Services Support.</p> <p>For more information about sharing images, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/share-custom-image.html"> Share or Unshare a Custom WorkSpaces Image</a>.</p> <note> <ul> <li> <p>To delete an image that has been shared, you must unshare the image before you delete it.</p> </li> <li> <p>Sharing Bring Your Own License (BYOL) images across Amazon Web Services accounts isn't supported at this time in Amazon Web Services GovCloud (US). To share BYOL images across accounts in Amazon Web Services GovCloud (US), contact Amazon Web Services Support.</p> </li> </ul> </note>

        Args:
            image_id (str): <p>The identifier of the image.</p>
            allow_copy_image (bool): <p>The permission to copy the image. This permission can be revoked only after an image has been shared.</p>
            shared_account_id (str): <p>The identifier of the Amazon Web Services account to share or unshare the image with.</p> <important> <p>Before sharing the image, confirm that you are sharing to the correct Amazon Web Services account ID.</p> </important>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.resource_unavailable_exception.ResourceUnavailableException: <p>The specified resource is not available.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.update_workspace_image_permission_request.UpdateWorkspaceImagePermissionRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.update_workspace_image_permission_result.UpdateWorkspaceImagePermissionResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.update_workspace_image_permission

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.update_workspace_image_permission.async_update_workspace_image_permission(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.update_workspace_image_permission

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.update_workspace_image_permission.async_update_workspace_image_permission(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateWorkspaceImagePermission")
        )
        input_: capo_workspaces.types.update_workspace_image_permission_request.UpdateWorkspaceImagePermissionRequest = {
            "image_id": image_id,
            "allow_copy_image": allow_copy_image,
            "shared_account_id": shared_account_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_workspaces_pool(
        self,
        *,
        pool_id: "capo_workspaces.types.workspaces_pool_id.WorkspacesPoolId",
        config_overrides: Optional[AsyncWorkSpacesClientConfig] = None,
        description: Optional[
            "capo_workspaces.types.update_description.UpdateDescription"
        ] = None,
        bundle_id: Optional["capo_workspaces.types.bundle_id.BundleId"] = None,
        directory_id: Optional["capo_workspaces.types.directory_id.DirectoryId"] = None,
        capacity: Optional["capo_workspaces.types.capacity.Capacity"] = None,
        application_settings: Optional[
            "capo_workspaces.types.application_settings_request.ApplicationSettingsRequest"
        ] = None,
        timeout_settings: Optional[
            "capo_workspaces.types.timeout_settings.TimeoutSettings"
        ] = None,
        running_mode: Optional[
            "capo_workspaces.types.pools_running_mode.PoolsRunningMode"
        ] = None,
    ) -> (
        "capo_workspaces.types.update_workspaces_pool_result.UpdateWorkspacesPoolResult"
    ):
        """<note> <p>End of support notice: On December 31, 2027, Amazon Web Services will end support for Amazon WorkSpaces Pools. After December 31, 2027, you will no longer be able to access the Amazon WorkSpaces Pools console or Amazon WorkSpaces Pools resources. For more information, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/wsp-pools-end-of-support.html">Amazon WorkSpaces Pools end of support</a>. </p> </note> <p>Updates the specified pool.</p>

        Args:
            pool_id (str): <p>The identifier of the specified pool to update.</p>
            description (str, optional): <p>Describes the specified pool to update.</p>
            bundle_id (str, optional): <p>The identifier of the bundle.</p>
            directory_id (str, optional): <p>The identifier of the directory.</p>
            capacity (capo_workspaces.types.capacity.Capacity, optional): <p>The desired capacity for the pool.</p>
            application_settings (capo_workspaces.types.application_settings_request.ApplicationSettingsRequest, optional): <p>The persistent application settings for users in the pool.</p>
            timeout_settings (capo_workspaces.types.timeout_settings.TimeoutSettings, optional): <p>Indicates the timeout settings of the specified pool.</p>
            running_mode (capo_workspaces.types.pools_running_mode.PoolsRunningMode, optional): <p>The desired running mode for the pool. The running mode can only be updated when the pool is in a stopped state.</p>

        Raises:
            capo_workspaces.errors.access_denied_exception.AccessDeniedException: <p>The user is not authorized to access a resource.</p>
            capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException: <p>One or more parameter values are not valid.</p>
            capo_workspaces.errors.invalid_resource_state_exception.InvalidResourceStateException: <p>The state of the resource is not valid for this operation.</p>
            capo_workspaces.errors.operation_in_progress_exception.OperationInProgressException: <p>The properties of this WorkSpace are currently being modified. Try again in a moment.</p>
            capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException: <p>This operation is not supported.</p>
            capo_workspaces.errors.resource_limit_exceeded_exception.ResourceLimitExceededException: <p>Your resource limits have been exceeded.</p>
            capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_workspaces.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces.types.update_workspaces_pool_request.UpdateWorkspacesPoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces.types.update_workspaces_pool_result.UpdateWorkspacesPoolResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_workspaces._operations.workspaces_service.aws_json1_1.update_workspaces_pool

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.aws_json1_1.update_workspaces_pool.async_update_workspaces_pool(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces._operations.workspaces_service.rpcv2_cbor.update_workspaces_pool

                (
                    output,
                    http_response,
                ) = await capo_workspaces._operations.workspaces_service.rpcv2_cbor.update_workspaces_pool.async_update_workspaces_pool(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateWorkspacesPool")
        )
        input_: capo_workspaces.types.update_workspaces_pool_request.UpdateWorkspacesPoolRequest = {
            "pool_id": pool_id
        }
        if description is not None:
            input_["description"] = description
        if bundle_id is not None:
            input_["bundle_id"] = bundle_id
        if directory_id is not None:
            input_["directory_id"] = directory_id
        if capacity is not None:
            input_["capacity"] = capacity
        if application_settings is not None:
            input_["application_settings"] = application_settings
        if timeout_settings is not None:
            input_["timeout_settings"] = timeout_settings
        if running_mode is not None:
            input_["running_mode"] = running_mode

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
