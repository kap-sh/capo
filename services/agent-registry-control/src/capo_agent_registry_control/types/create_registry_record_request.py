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
    """<p>Client token for idempotency</p>"""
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
def serialize_json(value: CreateRegistryRecordRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_agent_registry_control.types.record_type

    out["recordType"] = capo_agent_registry_control.types.record_type.serialize_json(
        value["record_type"]
    )
    if "descriptors" in value:
        import capo_agent_registry_control.types.descriptors

        out["descriptors"] = (
            capo_agent_registry_control.types.descriptors.serialize_json(
                value["descriptors"]
            )
        )
    if "artifact" in value:
        import capo_agent_registry_control.types.registry_record_artifact_upload

        out["artifact"] = (
            capo_agent_registry_control.types.registry_record_artifact_upload.serialize_json(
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
            capo_agent_registry_control.types.provenance_list.serialize_json(
                value["provenance"]
            )
        )
    if "custom_metadata" in value:
        out["customMetadata"] = value["custom_metadata"]
    if "tags" in value:
        import capo_agent_registry_control.types.tags_map

        out["tags"] = capo_agent_registry_control.types.tags_map.serialize_json(
            value["tags"]
        )
    return out


def deserialize_json(data: dict) -> CreateRegistryRecordRequest:
    out: CreateRegistryRecordRequest = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    else:
        out["registry_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("recordType") is not None:
        import capo_agent_registry_control.types.record_type

        out["record_type"] = (
            capo_agent_registry_control.types.record_type.deserialize_json(
                data["recordType"]
            )
        )
    else:
        import typing

        out["record_type"] = typing.cast(
            "capo_agent_registry_control.types.record_type.RecordType", ""
        )
    if data.get("descriptors") is not None:
        import capo_agent_registry_control.types.descriptors

        out["descriptors"] = (
            capo_agent_registry_control.types.descriptors.deserialize_json(
                data["descriptors"]
            )
        )
    if data.get("artifact") is not None:
        import capo_agent_registry_control.types.registry_record_artifact_upload

        out["artifact"] = (
            capo_agent_registry_control.types.registry_record_artifact_upload.deserialize_json(
                data["artifact"]
            )
        )
    if data.get("recordVersion") is not None:
        out["record_version"] = data["recordVersion"]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("provenance") is not None:
        import capo_agent_registry_control.types.provenance_list

        out["provenance"] = (
            capo_agent_registry_control.types.provenance_list.deserialize_json(
                data["provenance"]
            )
        )
    if data.get("customMetadata") is not None:
        out["custom_metadata"] = data["customMetadata"]
    if data.get("tags") is not None:
        import capo_agent_registry_control.types.tags_map

        out["tags"] = capo_agent_registry_control.types.tags_map.deserialize_json(
            data["tags"]
        )
    return out


def redact_sensitive(value: CreateRegistryRecordRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "descriptors" in value:
        import capo_agent_registry_control.types.descriptors

        out["descriptors"] = (
            capo_agent_registry_control.types.descriptors.redact_sensitive(
                value["descriptors"]
            )
        )
    if "artifact" in value:
        import capo_agent_registry_control.types.registry_record_artifact_upload

        out["artifact"] = (
            capo_agent_registry_control.types.registry_record_artifact_upload.redact_sensitive(
                value["artifact"]
            )
        )
    if "custom_metadata" in value:
        out["custom_metadata"] = "*** Sensitive Data Redacted ***"
    return out
