"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdateRegistryRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.record_visibility_configuration_update
    import capo_agent_registry_control.types.registry_identifier
    import capo_agent_registry_control.types.registry_name
    import capo_agent_registry_control.types.updated_approval_configuration
    import capo_agent_registry_control.types.updated_auto_detection_configuration
    import capo_agent_registry_control.types.updated_custom_metadata_schema_configuration
    import capo_agent_registry_control.types.updated_description
    import capo_agent_registry_control.types.updated_discovery_configuration


class UpdateRegistryRequest(TypedDict, closed=True):
    registry_id: (
        "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier"
    )
    """<p>The identifier of the registry to update (ARN or ID)</p>"""
    name: NotRequired["capo_agent_registry_control.types.registry_name.RegistryName"]
    """<p>The updated name of the registry</p>"""
    description: NotRequired[
        "capo_agent_registry_control.types.updated_description.UpdatedDescription"
    ]
    """<p>The updated description of the registry</p>"""
    discovery_configuration: NotRequired[
        "capo_agent_registry_control.types.updated_discovery_configuration.UpdatedDiscoveryConfiguration"
    ]
    """<p>The updated discovery configuration. Changing the discovery authorization can break existing consumers that rely on the previous authorization type.</p>"""
    approval_configuration: NotRequired[
        "capo_agent_registry_control.types.updated_approval_configuration.UpdatedApprovalConfiguration"
    ]
    """<p>The updated approval configuration. The change applies only to records that move to PENDING_APPROVAL after the update; records already in PENDING_APPROVAL are unaffected.</p>"""
    custom_metadata_schema_configuration: NotRequired[
        "capo_agent_registry_control.types.updated_custom_metadata_schema_configuration.UpdatedCustomMetadataSchemaConfiguration"
    ]
    """<p>The new custom metadata schema configuration, which replaces the current one. You can add fields and allowed values, but you can't remove a field or an allowed value, or change a field's type.</p>"""
    auto_detection_configuration: NotRequired[
        "capo_agent_registry_control.types.updated_auto_detection_configuration.UpdatedAutoDetectionConfiguration"
    ]
    """<p>The updated auto-detection configuration for the registry, with PATCH semantics. Omit this field to leave the current configuration unchanged. Supply an empty wrapper to unset it. Supply <code>optionalValue</code> to replace it.</p>"""
    record_visibility_configuration: NotRequired[
        "capo_agent_registry_control.types.record_visibility_configuration_update.RecordVisibilityConfigurationUpdate"
    ]
    """<p>The change to the registry's record visibility configuration. Omit this field to leave the configuration unchanged, unless a failed update left a <code>pending</code> change. To use this field, you must also have the <code>agent-registry:PutRecordVisibilityConfiguration</code> permission on the registry.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateRegistryRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        import capo_agent_registry_control.types.updated_description

        out["description"] = (
            capo_agent_registry_control.types.updated_description.serialize_json(
                value["description"]
            )
        )
    if "discovery_configuration" in value:
        import capo_agent_registry_control.types.updated_discovery_configuration

        out["discoveryConfiguration"] = (
            capo_agent_registry_control.types.updated_discovery_configuration.serialize_json(
                value["discovery_configuration"]
            )
        )
    if "approval_configuration" in value:
        import capo_agent_registry_control.types.updated_approval_configuration

        out["approvalConfiguration"] = (
            capo_agent_registry_control.types.updated_approval_configuration.serialize_json(
                value["approval_configuration"]
            )
        )
    if "custom_metadata_schema_configuration" in value:
        import capo_agent_registry_control.types.updated_custom_metadata_schema_configuration

        out["customMetadataSchemaConfiguration"] = (
            capo_agent_registry_control.types.updated_custom_metadata_schema_configuration.serialize_json(
                value["custom_metadata_schema_configuration"]
            )
        )
    if "auto_detection_configuration" in value:
        import capo_agent_registry_control.types.updated_auto_detection_configuration

        out["autoDetectionConfiguration"] = (
            capo_agent_registry_control.types.updated_auto_detection_configuration.serialize_json(
                value["auto_detection_configuration"]
            )
        )
    if "record_visibility_configuration" in value:
        import capo_agent_registry_control.types.record_visibility_configuration_update

        out["recordVisibilityConfiguration"] = (
            capo_agent_registry_control.types.record_visibility_configuration_update.serialize_json(
                value["record_visibility_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateRegistryRequest:
    out: UpdateRegistryRequest = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    else:
        out["registry_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        import capo_agent_registry_control.types.updated_description

        out["description"] = (
            capo_agent_registry_control.types.updated_description.deserialize_json(
                data["description"]
            )
        )
    if data.get("discoveryConfiguration") is not None:
        import capo_agent_registry_control.types.updated_discovery_configuration

        out["discovery_configuration"] = (
            capo_agent_registry_control.types.updated_discovery_configuration.deserialize_json(
                data["discoveryConfiguration"]
            )
        )
    if data.get("approvalConfiguration") is not None:
        import capo_agent_registry_control.types.updated_approval_configuration

        out["approval_configuration"] = (
            capo_agent_registry_control.types.updated_approval_configuration.deserialize_json(
                data["approvalConfiguration"]
            )
        )
    if data.get("customMetadataSchemaConfiguration") is not None:
        import capo_agent_registry_control.types.updated_custom_metadata_schema_configuration

        out["custom_metadata_schema_configuration"] = (
            capo_agent_registry_control.types.updated_custom_metadata_schema_configuration.deserialize_json(
                data["customMetadataSchemaConfiguration"]
            )
        )
    if data.get("autoDetectionConfiguration") is not None:
        import capo_agent_registry_control.types.updated_auto_detection_configuration

        out["auto_detection_configuration"] = (
            capo_agent_registry_control.types.updated_auto_detection_configuration.deserialize_json(
                data["autoDetectionConfiguration"]
            )
        )
    if data.get("recordVisibilityConfiguration") is not None:
        import capo_agent_registry_control.types.record_visibility_configuration_update

        out["record_visibility_configuration"] = (
            capo_agent_registry_control.types.record_visibility_configuration_update.deserialize_json(
                data["recordVisibilityConfiguration"]
            )
        )
    return out


def redact_sensitive(value: UpdateRegistryRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        import capo_agent_registry_control.types.updated_description

        out["description"] = (
            capo_agent_registry_control.types.updated_description.redact_sensitive(
                value["description"]
            )
        )
    if "custom_metadata_schema_configuration" in value:
        import capo_agent_registry_control.types.updated_custom_metadata_schema_configuration

        out["custom_metadata_schema_configuration"] = (
            capo_agent_registry_control.types.updated_custom_metadata_schema_configuration.redact_sensitive(
                value["custom_metadata_schema_configuration"]
            )
        )
    if "record_visibility_configuration" in value:
        import capo_agent_registry_control.types.record_visibility_configuration_update

        out["record_visibility_configuration"] = (
            capo_agent_registry_control.types.record_visibility_configuration_update.redact_sensitive(
                value["record_visibility_configuration"]
            )
        )
    return out
