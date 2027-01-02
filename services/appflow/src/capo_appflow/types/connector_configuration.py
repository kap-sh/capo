"""Generated from Smithy shape ``com.amazonaws.appflow#ConnectorConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.arn
    import capo_appflow.types.authentication_config
    import capo_appflow.types.boolean
    import capo_appflow.types.connector_description
    import capo_appflow.types.connector_label
    import capo_appflow.types.connector_metadata
    import capo_appflow.types.connector_mode_list
    import capo_appflow.types.connector_name
    import capo_appflow.types.connector_owner
    import capo_appflow.types.connector_provisioning_config
    import capo_appflow.types.connector_provisioning_type
    import capo_appflow.types.connector_runtime_setting_list
    import capo_appflow.types.connector_type
    import capo_appflow.types.connector_type_list
    import capo_appflow.types.connector_version
    import capo_appflow.types.date
    import capo_appflow.types.logo_url
    import capo_appflow.types.registered_by
    import capo_appflow.types.scheduling_frequency_type_list
    import capo_appflow.types.supported_api_version_list
    import capo_appflow.types.supported_data_transfer_apis
    import capo_appflow.types.supported_data_transfer_type_list
    import capo_appflow.types.supported_operator_list
    import capo_appflow.types.supported_write_operation_list
    import capo_appflow.types.trigger_type_list


class ConnectorConfiguration(TypedDict, closed=True):
    can_use_as_source: "capo_appflow.types.boolean.Boolean"
    """<p> Specifies whether the connector can be used as a source. </p>"""
    can_use_as_destination: "capo_appflow.types.boolean.Boolean"
    """<p> Specifies whether the connector can be used as a destination. </p>"""
    supported_destination_connectors: NotRequired[
        "capo_appflow.types.connector_type_list.ConnectorTypeList"
    ]
    """<p> Lists the connectors that are available for use as destinations. </p>"""
    supported_scheduling_frequencies: NotRequired[
        "capo_appflow.types.scheduling_frequency_type_list.SchedulingFrequencyTypeList"
    ]
    """<p> Specifies the supported flow frequency for that connector. </p>"""
    is_private_link_enabled: "capo_appflow.types.boolean.Boolean"
    """<p> Specifies if PrivateLink is enabled for that connector. </p>"""
    is_private_link_endpoint_url_required: "capo_appflow.types.boolean.Boolean"
    """<p> Specifies if a PrivateLink endpoint URL is required. </p>"""
    supported_trigger_types: NotRequired[
        "capo_appflow.types.trigger_type_list.TriggerTypeList"
    ]
    """<p> Specifies the supported trigger types for the flow. </p>"""
    connector_metadata: NotRequired[
        "capo_appflow.types.connector_metadata.ConnectorMetadata"
    ]
    """<p> Specifies connector-specific metadata such as <code>oAuthScopes</code>, <code>supportedRegions</code>, <code>privateLinkServiceUrl</code>, and so on. </p>"""
    connector_type: NotRequired["capo_appflow.types.connector_type.ConnectorType"]
    """<p>The connector type.</p>"""
    connector_label: NotRequired["capo_appflow.types.connector_label.ConnectorLabel"]
    """<p>The label used for registering the connector.</p>"""
    connector_description: NotRequired[
        "capo_appflow.types.connector_description.ConnectorDescription"
    ]
    """<p>A description about the connector.</p>"""
    connector_owner: NotRequired["capo_appflow.types.connector_owner.ConnectorOwner"]
    """<p>The owner who developed the connector.</p>"""
    connector_name: NotRequired["capo_appflow.types.connector_name.ConnectorName"]
    """<p>The connector name.</p>"""
    connector_version: NotRequired[
        "capo_appflow.types.connector_version.ConnectorVersion"
    ]
    """<p>The connector version.</p>"""
    connector_arn: NotRequired["capo_appflow.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) for the registered connector.</p>"""
    connector_modes: NotRequired[
        "capo_appflow.types.connector_mode_list.ConnectorModeList"
    ]
    """<p>The connection modes that the connector supports.</p>"""
    authentication_config: NotRequired[
        "capo_appflow.types.authentication_config.AuthenticationConfig"
    ]
    """<p>The authentication config required for the connector.</p>"""
    connector_runtime_settings: NotRequired[
        "capo_appflow.types.connector_runtime_setting_list.ConnectorRuntimeSettingList"
    ]
    """<p>The required connector runtime settings.</p>"""
    supported_api_versions: NotRequired[
        "capo_appflow.types.supported_api_version_list.SupportedApiVersionList"
    ]
    """<p>A list of API versions that are supported by the connector.</p>"""
    supported_operators: NotRequired[
        "capo_appflow.types.supported_operator_list.SupportedOperatorList"
    ]
    """<p>A list of operators supported by the connector.</p>"""
    supported_write_operations: NotRequired[
        "capo_appflow.types.supported_write_operation_list.SupportedWriteOperationList"
    ]
    """<p>A list of write operations supported by the connector.</p>"""
    connector_provisioning_type: NotRequired[
        "capo_appflow.types.connector_provisioning_type.ConnectorProvisioningType"
    ]
    """<p>The provisioning type used to register the connector.</p>"""
    connector_provisioning_config: NotRequired[
        "capo_appflow.types.connector_provisioning_config.ConnectorProvisioningConfig"
    ]
    """<p>The configuration required for registering the connector.</p>"""
    logo_url: NotRequired["capo_appflow.types.logo_url.LogoURL"]
    """<p>Logo URL of the connector.</p>"""
    registered_at: NotRequired["capo_appflow.types.date.Date"]
    """<p>The date on which the connector was registered.</p>"""
    registered_by: NotRequired["capo_appflow.types.registered_by.RegisteredBy"]
    """<p>Information about who registered the connector.</p>"""
    supported_data_transfer_types: NotRequired[
        "capo_appflow.types.supported_data_transfer_type_list.SupportedDataTransferTypeList"
    ]
    """<p>The data transfer types that the connector supports.</p> <dl> <dt>RECORD</dt> <dd> <p>Structured records.</p> </dd> <dt>FILE</dt> <dd> <p>Files or binary data.</p> </dd> </dl>"""
    supported_data_transfer_apis: NotRequired[
        "capo_appflow.types.supported_data_transfer_apis.SupportedDataTransferApis"
    ]
    """<p>The APIs of the connector application that Amazon AppFlow can use to transfer your data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectorConfiguration:
    out: ConnectorConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("canUseAsSource") is not None:
        out["can_use_as_source"] = data["canUseAsSource"]
    else:
        out["can_use_as_source"] = False
    if data.get("canUseAsDestination") is not None:
        out["can_use_as_destination"] = data["canUseAsDestination"]
    else:
        out["can_use_as_destination"] = False
    if data.get("supportedDestinationConnectors") is not None:
        import capo_appflow.types.connector_type_list

        out["supported_destination_connectors"] = (
            capo_appflow.types.connector_type_list._deserialize_json(
                data["supportedDestinationConnectors"]
            )
        )
    if data.get("supportedSchedulingFrequencies") is not None:
        import capo_appflow.types.scheduling_frequency_type_list

        out["supported_scheduling_frequencies"] = (
            capo_appflow.types.scheduling_frequency_type_list._deserialize_json(
                data["supportedSchedulingFrequencies"]
            )
        )
    if data.get("isPrivateLinkEnabled") is not None:
        out["is_private_link_enabled"] = data["isPrivateLinkEnabled"]
    else:
        out["is_private_link_enabled"] = False
    if data.get("isPrivateLinkEndpointUrlRequired") is not None:
        out["is_private_link_endpoint_url_required"] = data[
            "isPrivateLinkEndpointUrlRequired"
        ]
    else:
        out["is_private_link_endpoint_url_required"] = False
    if data.get("supportedTriggerTypes") is not None:
        import capo_appflow.types.trigger_type_list

        out["supported_trigger_types"] = (
            capo_appflow.types.trigger_type_list._deserialize_json(
                data["supportedTriggerTypes"]
            )
        )
    if data.get("connectorMetadata") is not None:
        import capo_appflow.types.connector_metadata

        out["connector_metadata"] = (
            capo_appflow.types.connector_metadata._deserialize_json(
                data["connectorMetadata"]
            )
        )
    if data.get("connectorType") is not None:
        import capo_appflow.types.connector_type

        out["connector_type"] = capo_appflow.types.connector_type._deserialize_json(
            data["connectorType"]
        )
    if data.get("connectorLabel") is not None:
        out["connector_label"] = data["connectorLabel"]
    if data.get("connectorDescription") is not None:
        out["connector_description"] = data["connectorDescription"]
    if data.get("connectorOwner") is not None:
        out["connector_owner"] = data["connectorOwner"]
    if data.get("connectorName") is not None:
        out["connector_name"] = data["connectorName"]
    if data.get("connectorVersion") is not None:
        out["connector_version"] = data["connectorVersion"]
    if data.get("connectorArn") is not None:
        out["connector_arn"] = data["connectorArn"]
    if data.get("connectorModes") is not None:
        import capo_appflow.types.connector_mode_list

        out["connector_modes"] = (
            capo_appflow.types.connector_mode_list._deserialize_json(
                data["connectorModes"]
            )
        )
    if data.get("authenticationConfig") is not None:
        import capo_appflow.types.authentication_config

        out["authentication_config"] = (
            capo_appflow.types.authentication_config._deserialize_json(
                data["authenticationConfig"]
            )
        )
    if data.get("connectorRuntimeSettings") is not None:
        import capo_appflow.types.connector_runtime_setting_list

        out["connector_runtime_settings"] = (
            capo_appflow.types.connector_runtime_setting_list._deserialize_json(
                data["connectorRuntimeSettings"]
            )
        )
    if data.get("supportedApiVersions") is not None:
        import capo_appflow.types.supported_api_version_list

        out["supported_api_versions"] = (
            capo_appflow.types.supported_api_version_list._deserialize_json(
                data["supportedApiVersions"]
            )
        )
    if data.get("supportedOperators") is not None:
        import capo_appflow.types.supported_operator_list

        out["supported_operators"] = (
            capo_appflow.types.supported_operator_list._deserialize_json(
                data["supportedOperators"]
            )
        )
    if data.get("supportedWriteOperations") is not None:
        import capo_appflow.types.supported_write_operation_list

        out["supported_write_operations"] = (
            capo_appflow.types.supported_write_operation_list._deserialize_json(
                data["supportedWriteOperations"]
            )
        )
    if data.get("connectorProvisioningType") is not None:
        import capo_appflow.types.connector_provisioning_type

        out["connector_provisioning_type"] = (
            capo_appflow.types.connector_provisioning_type._deserialize_json(
                data["connectorProvisioningType"]
            )
        )
    if data.get("connectorProvisioningConfig") is not None:
        import capo_appflow.types.connector_provisioning_config

        out["connector_provisioning_config"] = (
            capo_appflow.types.connector_provisioning_config._deserialize_json(
                data["connectorProvisioningConfig"]
            )
        )
    if data.get("logoURL") is not None:
        out["logo_url"] = data["logoURL"]
    if data.get("registeredAt") is not None:
        import capo_appflow.types.date

        out["registered_at"] = capo_appflow.types.date._deserialize_json(
            data["registeredAt"]
        )
    if data.get("registeredBy") is not None:
        out["registered_by"] = data["registeredBy"]
    if data.get("supportedDataTransferTypes") is not None:
        import capo_appflow.types.supported_data_transfer_type_list

        out["supported_data_transfer_types"] = (
            capo_appflow.types.supported_data_transfer_type_list._deserialize_json(
                data["supportedDataTransferTypes"]
            )
        )
    if data.get("supportedDataTransferApis") is not None:
        import capo_appflow.types.supported_data_transfer_apis

        out["supported_data_transfer_apis"] = (
            capo_appflow.types.supported_data_transfer_apis._deserialize_json(
                data["supportedDataTransferApis"]
            )
        )
    return out
