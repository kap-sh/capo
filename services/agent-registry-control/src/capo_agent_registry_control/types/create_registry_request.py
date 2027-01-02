"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#CreateRegistryRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.approval_configuration
    import capo_agent_registry_control.types.auto_detection_configuration
    import capo_agent_registry_control.types.client_token
    import capo_agent_registry_control.types.custom_metadata_schema_configuration
    import capo_agent_registry_control.types.description
    import capo_agent_registry_control.types.discovery_configuration
    import capo_agent_registry_control.types.encryption_configuration
    import capo_agent_registry_control.types.record_visibility_configuration_document
    import capo_agent_registry_control.types.registry_name
    import capo_agent_registry_control.types.tags_map


class CreateRegistryRequest(TypedDict, closed=True):
    name: "capo_agent_registry_control.types.registry_name.RegistryName"
    """<p>The name of the registry</p>"""
    description: NotRequired[
        "capo_agent_registry_control.types.description.Description"
    ]
    """<p>The description of the registry</p>"""
    encryption_configuration: NotRequired[
        "capo_agent_registry_control.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The optional server-side encryption configuration for the registry. When you provide this field, the specified customer-managed Amazon Web Services KMS key encrypts the registry's content. Omit this field to use an Amazon Web Services-owned encryption key. You cannot change the encryption configuration after registry creation.</p>"""
    discovery_configuration: NotRequired[
        "capo_agent_registry_control.types.discovery_configuration.DiscoveryConfiguration"
    ]
    """<p>Discovery configuration for the registry</p>"""
    client_token: NotRequired[
        "capo_agent_registry_control.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. The Amazon Web Services SDKs and the Amazon Web Services CLI generate one for you. If you call the API directly, you must provide one. If you retry a request with the same client token and the same parameters, the service returns the original registry instead of creating a new one.</p>"""
    tags: NotRequired["capo_agent_registry_control.types.tags_map.TagsMap"]
    """<p>Tags to associate with the registry</p>"""
    approval_configuration: NotRequired[
        "capo_agent_registry_control.types.approval_configuration.ApprovalConfiguration"
    ]
    """<p>Approval configuration for registry records</p>"""
    custom_metadata_schema_configuration: NotRequired[
        "capo_agent_registry_control.types.custom_metadata_schema_configuration.CustomMetadataSchemaConfiguration"
    ]
    """<p>The optional custom metadata schema configuration for the registry. When provided, registry records can carry structured metadata validated against this schema.</p>"""
    auto_detection_configuration: NotRequired[
        "capo_agent_registry_control.types.auto_detection_configuration.AutoDetectionConfiguration"
    ]
    """<p>The optional auto-detection configuration for the registry. When provided, the registry is automatically populated with resources discovered according to the configuration. Omit this field for registries whose records are managed exclusively through the Agent Registry Control API.</p>"""
    record_visibility_configuration: NotRequired[
        "capo_agent_registry_control.types.record_visibility_configuration_document.RecordVisibilityConfigurationDocument"
    ]
    """<p>The registry's record visibility configuration, as a stringified JSON object. It controls which records each caller can discover. To use this field, you must also have the <code>agent-registry:PutRecordVisibilityConfiguration</code> permission on <code>registry/*</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateRegistryRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "encryption_configuration" in value:
        import capo_agent_registry_control.types.encryption_configuration

        out["encryptionConfiguration"] = (
            capo_agent_registry_control.types.encryption_configuration._serialize_json(
                value["encryption_configuration"]
            )
        )
    if "discovery_configuration" in value:
        import capo_agent_registry_control.types.discovery_configuration

        out["discoveryConfiguration"] = (
            capo_agent_registry_control.types.discovery_configuration._serialize_json(
                value["discovery_configuration"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_agent_registry_control.types.tags_map

        out["tags"] = capo_agent_registry_control.types.tags_map._serialize_json(
            value["tags"]
        )
    if "approval_configuration" in value:
        import capo_agent_registry_control.types.approval_configuration

        out["approvalConfiguration"] = (
            capo_agent_registry_control.types.approval_configuration._serialize_json(
                value["approval_configuration"]
            )
        )
    if "custom_metadata_schema_configuration" in value:
        import capo_agent_registry_control.types.custom_metadata_schema_configuration

        out["customMetadataSchemaConfiguration"] = (
            capo_agent_registry_control.types.custom_metadata_schema_configuration._serialize_json(
                value["custom_metadata_schema_configuration"]
            )
        )
    if "auto_detection_configuration" in value:
        import capo_agent_registry_control.types.auto_detection_configuration

        out["autoDetectionConfiguration"] = (
            capo_agent_registry_control.types.auto_detection_configuration._serialize_json(
                value["auto_detection_configuration"]
            )
        )
    if "record_visibility_configuration" in value:
        out["recordVisibilityConfiguration"] = value["record_visibility_configuration"]
    return out


def _redact_sensitive(value: CreateRegistryRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "custom_metadata_schema_configuration" in value:
        out["custom_metadata_schema_configuration"] = "*** Sensitive Data Redacted ***"
    if "record_visibility_configuration" in value:
        out["record_visibility_configuration"] = "*** Sensitive Data Redacted ***"
    return out
