"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdateRegistryRecordRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.provenance_list
    import capo_agent_registry_control.types.record_identifier
    import capo_agent_registry_control.types.record_type
    import capo_agent_registry_control.types.registry_identifier
    import capo_agent_registry_control.types.registry_record_name
    import capo_agent_registry_control.types.registry_record_version
    import capo_agent_registry_control.types.updated_custom_metadata_map
    import capo_agent_registry_control.types.updated_description
    import capo_agent_registry_control.types.updated_descriptors
    import capo_agent_registry_control.types.updated_display_name
    import capo_agent_registry_control.types.updated_registry_record_artifact


class UpdateRegistryRecordRequest(TypedDict, closed=True):
    registry_id: (
        "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier"
    )
    """<p>The identifier of the registry containing the record (ARN or ID)</p>"""
    record_id: "capo_agent_registry_control.types.record_identifier.RecordIdentifier"
    """<p>The identifier of the registry record to update (ARN or ID)</p>"""
    name: NotRequired[
        "capo_agent_registry_control.types.registry_record_name.RegistryRecordName"
    ]
    """<p>The updated name of the registry record. Omit to leave the name unchanged.</p>"""
    display_name: NotRequired[
        "capo_agent_registry_control.types.updated_display_name.UpdatedDisplayName"
    ]
    """<p>The updated display name of the registry record. Omit to leave the display name unchanged; provide an empty wrapper to unset it.</p>"""
    description: NotRequired[
        "capo_agent_registry_control.types.updated_description.UpdatedDescription"
    ]
    """<p>The updated description of the registry record. Omit to leave the description unchanged; provide an empty wrapper to unset it.</p>"""
    record_type: NotRequired["capo_agent_registry_control.types.record_type.RecordType"]
    """<p>The updated type of the registry record. Omit to leave the record type unchanged.</p>"""
    descriptors: NotRequired[
        "capo_agent_registry_control.types.updated_descriptors.UpdatedDescriptors"
    ]
    """<p>The updated typed descriptor content for the registry record. Omit to leave the descriptors unchanged.</p>"""
    artifact: NotRequired[
        "capo_agent_registry_control.types.updated_registry_record_artifact.UpdatedRegistryRecordArtifact"
    ]
    """<p>The change to the record's uploaded skill package. Omit it to keep the current package, specify an empty object to remove an uploaded package, or specify <code>optionalValue</code> to upload a new package. An empty object doesn't remove a package that the record synchronizes from a source. To stop that synchronization, remove <code>skillPackage</code>. A request that changes <code>skillMd.data</code> replaces the record's package with that text, even if you omit this member.</p>"""
    record_version: NotRequired[
        "capo_agent_registry_control.types.registry_record_version.RegistryRecordVersion"
    ]
    """<p>The updated version of the registry record. Omit to leave the version unchanged.</p>"""
    custom_metadata: NotRequired[
        "capo_agent_registry_control.types.updated_custom_metadata_map.UpdatedCustomMetadataMap"
    ]
    """<p>The updated custom metadata for the registry record. Values can be strings (maximum 128 characters) or native JSON booleans (<code>true</code> or <code>false</code>). Omit to leave the existing metadata unchanged. Supply the wrapper with a full replacement set to update, or with a null value to clear all metadata.</p>"""
    trigger_synchronization: NotRequired["bool"]
    """<p>Specifies whether to synchronize the record's descriptor content from its source. For a skill record, the registry reads the stored <code>skillMd.source</code> or <code>skillPackage.source</code> again, because it doesn't watch the source for changes. For a GitHub source, the operation also returns a new authorization link when one is needed. An update that sets a different skill source starts a synchronization even if you omit this member.</p>"""
    force_authentication: NotRequired["bool"]
    """<p>Specifies whether to ask a GitHub user to authorize access again, even when the current authorization still works, for example to use a different GitHub account. You can use it only together with <code>triggerSynchronization</code>, for a GitHub source whose credential provider uses the <code>AUTHORIZATION_CODE</code> grant. The new authorization also replaces the one that the same IAM principal's other records in the registry use for the same host, credential provider, scopes, and custom parameters.</p>"""
    provenance: NotRequired[
        "capo_agent_registry_control.types.provenance_list.ProvenanceList"
    ]
    """<p>The provenance lineage re-assertion for the registry record. This field is reserved for the Amazon Web Services Agent Registry auto-detection service principal. Requests that include this field from other callers are rejected. The source identity of an existing lineage is immutable; a re-assertion may only refresh the source details.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateRegistryRecordRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "display_name" in value:
        import capo_agent_registry_control.types.updated_display_name

        out["displayName"] = (
            capo_agent_registry_control.types.updated_display_name.serialize_json(
                value["display_name"]
            )
        )
    if "description" in value:
        import capo_agent_registry_control.types.updated_description

        out["description"] = (
            capo_agent_registry_control.types.updated_description.serialize_json(
                value["description"]
            )
        )
    if "record_type" in value:
        import capo_agent_registry_control.types.record_type

        out["recordType"] = (
            capo_agent_registry_control.types.record_type.serialize_json(
                value["record_type"]
            )
        )
    if "descriptors" in value:
        import capo_agent_registry_control.types.updated_descriptors

        out["descriptors"] = (
            capo_agent_registry_control.types.updated_descriptors.serialize_json(
                value["descriptors"]
            )
        )
    if "artifact" in value:
        import capo_agent_registry_control.types.updated_registry_record_artifact

        out["artifact"] = (
            capo_agent_registry_control.types.updated_registry_record_artifact.serialize_json(
                value["artifact"]
            )
        )
    if "record_version" in value:
        out["recordVersion"] = value["record_version"]
    if "custom_metadata" in value:
        import capo_agent_registry_control.types.updated_custom_metadata_map

        out["customMetadata"] = (
            capo_agent_registry_control.types.updated_custom_metadata_map.serialize_json(
                value["custom_metadata"]
            )
        )
    if "trigger_synchronization" in value:
        out["triggerSynchronization"] = value["trigger_synchronization"]
    if "force_authentication" in value:
        out["forceAuthentication"] = value["force_authentication"]
    if "provenance" in value:
        import capo_agent_registry_control.types.provenance_list

        out["provenance"] = (
            capo_agent_registry_control.types.provenance_list.serialize_json(
                value["provenance"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateRegistryRecordRequest:
    out: UpdateRegistryRecordRequest = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    else:
        out["registry_id"] = ""
    if data.get("recordId") is not None:
        out["record_id"] = data["recordId"]
    else:
        out["record_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("displayName") is not None:
        import capo_agent_registry_control.types.updated_display_name

        out["display_name"] = (
            capo_agent_registry_control.types.updated_display_name.deserialize_json(
                data["displayName"]
            )
        )
    if data.get("description") is not None:
        import capo_agent_registry_control.types.updated_description

        out["description"] = (
            capo_agent_registry_control.types.updated_description.deserialize_json(
                data["description"]
            )
        )
    if data.get("recordType") is not None:
        import capo_agent_registry_control.types.record_type

        out["record_type"] = (
            capo_agent_registry_control.types.record_type.deserialize_json(
                data["recordType"]
            )
        )
    if data.get("descriptors") is not None:
        import capo_agent_registry_control.types.updated_descriptors

        out["descriptors"] = (
            capo_agent_registry_control.types.updated_descriptors.deserialize_json(
                data["descriptors"]
            )
        )
    if data.get("artifact") is not None:
        import capo_agent_registry_control.types.updated_registry_record_artifact

        out["artifact"] = (
            capo_agent_registry_control.types.updated_registry_record_artifact.deserialize_json(
                data["artifact"]
            )
        )
    if data.get("recordVersion") is not None:
        out["record_version"] = data["recordVersion"]
    if data.get("customMetadata") is not None:
        import capo_agent_registry_control.types.updated_custom_metadata_map

        out["custom_metadata"] = (
            capo_agent_registry_control.types.updated_custom_metadata_map.deserialize_json(
                data["customMetadata"]
            )
        )
    if data.get("triggerSynchronization") is not None:
        out["trigger_synchronization"] = data["triggerSynchronization"]
    if data.get("forceAuthentication") is not None:
        out["force_authentication"] = data["forceAuthentication"]
    if data.get("provenance") is not None:
        import capo_agent_registry_control.types.provenance_list

        out["provenance"] = (
            capo_agent_registry_control.types.provenance_list.deserialize_json(
                data["provenance"]
            )
        )
    return out


def redact_sensitive(value: UpdateRegistryRecordRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        import capo_agent_registry_control.types.updated_description

        out["description"] = (
            capo_agent_registry_control.types.updated_description.redact_sensitive(
                value["description"]
            )
        )
    if "descriptors" in value:
        import capo_agent_registry_control.types.updated_descriptors

        out["descriptors"] = (
            capo_agent_registry_control.types.updated_descriptors.redact_sensitive(
                value["descriptors"]
            )
        )
    if "artifact" in value:
        import capo_agent_registry_control.types.updated_registry_record_artifact

        out["artifact"] = (
            capo_agent_registry_control.types.updated_registry_record_artifact.redact_sensitive(
                value["artifact"]
            )
        )
    if "custom_metadata" in value:
        import capo_agent_registry_control.types.updated_custom_metadata_map

        out["custom_metadata"] = (
            capo_agent_registry_control.types.updated_custom_metadata_map.redact_sensitive(
                value["custom_metadata"]
            )
        )
    return out
