"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#GetRegistryResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.approval_configuration
    import capo_agent_registry_control.types.auto_detection
    import capo_agent_registry_control.types.custom_metadata_schema_configuration
    import capo_agent_registry_control.types.date_timestamp
    import capo_agent_registry_control.types.description
    import capo_agent_registry_control.types.discovery_configuration
    import capo_agent_registry_control.types.encryption_configuration
    import capo_agent_registry_control.types.record_visibility_configuration_state
    import capo_agent_registry_control.types.registry_arn
    import capo_agent_registry_control.types.registry_id
    import capo_agent_registry_control.types.registry_name
    import capo_agent_registry_control.types.registry_status


class GetRegistryResponse(TypedDict, closed=True):
    name: "capo_agent_registry_control.types.registry_name.RegistryName"
    """<p>The name of the registry</p>"""
    description: NotRequired[
        "capo_agent_registry_control.types.description.Description"
    ]
    """<p>The description of the registry</p>"""
    registry_id: "capo_agent_registry_control.types.registry_id.RegistryId"
    """<p>The unique identifier of the registry</p>"""
    registry_arn: "capo_agent_registry_control.types.registry_arn.RegistryArn"
    """<p>The ARN of the registry</p>"""
    discovery_configuration: NotRequired[
        "capo_agent_registry_control.types.discovery_configuration.DiscoveryConfiguration"
    ]
    """<p>Discovery configuration for the registry</p>"""
    encryption_configuration: NotRequired[
        "capo_agent_registry_control.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The server-side encryption configuration for the registry. Appears only when a customer-managed Amazon Web Services KMS key encrypts the registry.</p>"""
    approval_configuration: NotRequired[
        "capo_agent_registry_control.types.approval_configuration.ApprovalConfiguration"
    ]
    """<p>Approval configuration for registry records</p>"""
    custom_metadata_schema_configuration: NotRequired[
        "capo_agent_registry_control.types.custom_metadata_schema_configuration.CustomMetadataSchemaConfiguration"
    ]
    """<p>The custom metadata schema configuration for this registry, if one has been defined.</p>"""
    status: "capo_agent_registry_control.types.registry_status.RegistryStatus"
    """<p>Current status of the registry</p>"""
    status_reason: NotRequired["str"]
    """<p>The reason for the current status. Typically populated when the status indicates a failure state.</p>"""
    auto_detection: NotRequired[
        "capo_agent_registry_control.types.auto_detection.AutoDetection"
    ]
    """<p>The registry's auto-detection properties, including the requested configuration and the current detection status. Present only when auto-detection was configured for the registry.</p>"""
    record_visibility_configuration_state: NotRequired[
        "capo_agent_registry_control.types.record_visibility_configuration_state.RecordVisibilityConfigurationState"
    ]
    """<p>The registry's record visibility configuration and any pending change. Only the registry owner's account receives this member. Absent when the registry has no configuration and no pending change.</p>"""
    created_at: "capo_agent_registry_control.types.date_timestamp.DateTimestamp"
    """<p>The timestamp when the registry was created</p>"""
    updated_at: "capo_agent_registry_control.types.date_timestamp.DateTimestamp"
    """<p>The timestamp when the registry was last updated</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRegistryResponse:
    out: GetRegistryResponse = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    else:
        out["registry_id"] = ""
    if data.get("registryArn") is not None:
        out["registry_arn"] = data["registryArn"]
    else:
        out["registry_arn"] = ""
    if data.get("discoveryConfiguration") is not None:
        import capo_agent_registry_control.types.discovery_configuration

        out["discovery_configuration"] = (
            capo_agent_registry_control.types.discovery_configuration._deserialize_json(
                data["discoveryConfiguration"]
            )
        )
    if data.get("encryptionConfiguration") is not None:
        import capo_agent_registry_control.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_agent_registry_control.types.encryption_configuration._deserialize_json(
                data["encryptionConfiguration"]
            )
        )
    if data.get("approvalConfiguration") is not None:
        import capo_agent_registry_control.types.approval_configuration

        out["approval_configuration"] = (
            capo_agent_registry_control.types.approval_configuration._deserialize_json(
                data["approvalConfiguration"]
            )
        )
    if data.get("customMetadataSchemaConfiguration") is not None:
        import capo_agent_registry_control.types.custom_metadata_schema_configuration

        out["custom_metadata_schema_configuration"] = (
            capo_agent_registry_control.types.custom_metadata_schema_configuration._deserialize_json(
                data["customMetadataSchemaConfiguration"]
            )
        )
    if data.get("status") is not None:
        import capo_agent_registry_control.types.registry_status

        out["status"] = (
            capo_agent_registry_control.types.registry_status._deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_agent_registry_control.types.registry_status.RegistryStatus", ""
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("autoDetection") is not None:
        import capo_agent_registry_control.types.auto_detection

        out["auto_detection"] = (
            capo_agent_registry_control.types.auto_detection._deserialize_json(
                data["autoDetection"]
            )
        )
    if data.get("recordVisibilityConfigurationState") is not None:
        import capo_agent_registry_control.types.record_visibility_configuration_state

        out["record_visibility_configuration_state"] = (
            capo_agent_registry_control.types.record_visibility_configuration_state._deserialize_json(
                data["recordVisibilityConfigurationState"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_agent_registry_control.types.date_timestamp

        out["created_at"] = (
            capo_agent_registry_control.types.date_timestamp._deserialize_json(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_agent_registry_control.types.date_timestamp

        out["updated_at"] = (
            capo_agent_registry_control.types.date_timestamp._deserialize_json(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out


def _redact_sensitive(value: GetRegistryResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "custom_metadata_schema_configuration" in value:
        out["custom_metadata_schema_configuration"] = "*** Sensitive Data Redacted ***"
    if "record_visibility_configuration_state" in value:
        import capo_agent_registry_control.types.record_visibility_configuration_state

        out["record_visibility_configuration_state"] = (
            capo_agent_registry_control.types.record_visibility_configuration_state._redact_sensitive(
                value["record_visibility_configuration_state"]
            )
        )
    return out
