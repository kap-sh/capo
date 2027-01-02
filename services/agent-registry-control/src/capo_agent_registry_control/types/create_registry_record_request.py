"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#CreateRegistryRecordRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.client_token
    import capo_agent_registry_control.types.custom_metadata_document
    import capo_agent_registry_control.types.description
    import capo_agent_registry_control.types.descriptors
    import capo_agent_registry_control.types.provenance_list
    import capo_agent_registry_control.types.record_type
    import capo_agent_registry_control.types.registry_identifier
    import capo_agent_registry_control.types.registry_record_artifact_upload
    import capo_agent_registry_control.types.registry_record_display_name
    import capo_agent_registry_control.types.registry_record_name
    import capo_agent_registry_control.types.registry_record_version
    import capo_agent_registry_control.types.tags_map


class CreateRegistryRecordRequest(TypedDict, closed=True):
    registry_id: (
        "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier"
    )
    """<p>The identifier of the registry in which to create the record (ARN or ID)</p>"""
    name: "capo_agent_registry_control.types.registry_record_name.RegistryRecordName"
    """<p>The name of the registry record</p>"""
    display_name: NotRequired[
        "capo_agent_registry_control.types.registry_record_display_name.RegistryRecordDisplayName"
    ]
    """<p>The human-readable display name of the registry record</p>"""
    description: NotRequired[
        "capo_agent_registry_control.types.description.Description"
    ]
    """<p>The description of the registry record</p>"""
    record_type: "capo_agent_registry_control.types.record_type.RecordType"
    """<p>The type of the registry record, which determines the descriptor format</p>"""
    descriptors: NotRequired[
        "capo_agent_registry_control.types.descriptors.Descriptors"
    ]
    """<p>The typed descriptor content for the registry record</p>"""
    artifact: NotRequired[
        "capo_agent_registry_control.types.registry_record_artifact_upload.RegistryRecordArtifactUpload"
    ]
    """<p>The skill package to store with the record, for a record of type <code>SKILL</code> with an <code>agentSkillsDefinition</code> descriptor. The registry validates the package after the operation returns and sets <code>skillMd.data</code> from the package's SKILL.md. A request that uploads a package can't also set a skill source or send new <code>skillMd.data</code>.</p>"""
    record_version: NotRequired[
        "capo_agent_registry_control.types.registry_record_version.RegistryRecordVersion"
    ]
    """<p>The version of the registry record</p>"""
    client_token: NotRequired[
        "capo_agent_registry_control.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. The Amazon Web Services SDKs and the Amazon Web Services CLI generate one for you. If you call the API directly, you must provide one. If you retry a request with the same client token and the same parameters, the service returns the original record instead of creating a new one.</p>"""
    provenance: NotRequired[
        "capo_agent_registry_control.types.provenance_list.ProvenanceList"
    ]
    """<p>The provenance lineage entries for the registry record. This field is reserved for the Amazon Web Services Agent Registry auto-detection service principal. Requests that include this field from other callers are rejected.</p>"""
    custom_metadata: NotRequired[
        "capo_agent_registry_control.types.custom_metadata_document.CustomMetadataDocument"
    ]
    """<p>The custom metadata for the record. Values are strings or JSON booleans.</p>"""
    tags: NotRequired["capo_agent_registry_control.types.tags_map.TagsMap"]
    """<p>Tags to associate with the registry record</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateRegistryRecordRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_agent_registry_control.types.record_type

    out["recordType"] = capo_agent_registry_control.types.record_type._serialize_json(
        value["record_type"]
    )
    if "descriptors" in value:
        import capo_agent_registry_control.types.descriptors

        out["descriptors"] = (
            capo_agent_registry_control.types.descriptors._serialize_json(
                value["descriptors"]
            )
        )
    if "artifact" in value:
        import capo_agent_registry_control.types.registry_record_artifact_upload

        out["artifact"] = (
            capo_agent_registry_control.types.registry_record_artifact_upload._serialize_json(
                value["artifact"]
            )
        )
    if "record_version" in value:
        out["recordVersion"] = value["record_version"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "provenance" in value:
        import capo_agent_registry_control.types.provenance_list

        out["provenance"] = (
            capo_agent_registry_control.types.provenance_list._serialize_json(
                value["provenance"]
            )
        )
    if "custom_metadata" in value:
        out["customMetadata"] = value["custom_metadata"]
    if "tags" in value:
        import capo_agent_registry_control.types.tags_map

        out["tags"] = capo_agent_registry_control.types.tags_map._serialize_json(
            value["tags"]
        )
    return out


def _redact_sensitive(value: CreateRegistryRecordRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "descriptors" in value:
        import capo_agent_registry_control.types.descriptors

        out["descriptors"] = (
            capo_agent_registry_control.types.descriptors._redact_sensitive(
                value["descriptors"]
            )
        )
    if "artifact" in value:
        import capo_agent_registry_control.types.registry_record_artifact_upload

        out["artifact"] = (
            capo_agent_registry_control.types.registry_record_artifact_upload._redact_sensitive(
                value["artifact"]
            )
        )
    if "custom_metadata" in value:
        out["custom_metadata"] = "*** Sensitive Data Redacted ***"
    return out
