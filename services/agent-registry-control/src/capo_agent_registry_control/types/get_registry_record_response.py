"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#GetRegistryRecordResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.creator_account_id
    import capo_agent_registry_control.types.custom_metadata_document
    import capo_agent_registry_control.types.custom_metadata_schema_compliance_status
    import capo_agent_registry_control.types.date_timestamp
    import capo_agent_registry_control.types.description
    import capo_agent_registry_control.types.descriptors
    import capo_agent_registry_control.types.provenance_list
    import capo_agent_registry_control.types.quarantine_action_reason
    import capo_agent_registry_control.types.quarantine_actor_account_id
    import capo_agent_registry_control.types.quarantine_status
    import capo_agent_registry_control.types.record_type
    import capo_agent_registry_control.types.registry_arn
    import capo_agent_registry_control.types.registry_record_arn
    import capo_agent_registry_control.types.registry_record_artifact_download
    import capo_agent_registry_control.types.registry_record_display_name
    import capo_agent_registry_control.types.registry_record_id
    import capo_agent_registry_control.types.registry_record_name
    import capo_agent_registry_control.types.registry_record_publisher_association
    import capo_agent_registry_control.types.registry_record_status
    import capo_agent_registry_control.types.registry_record_synchronized_source
    import capo_agent_registry_control.types.registry_record_version


class GetRegistryRecordResponse(TypedDict, closed=True):
    registry_arn: "capo_agent_registry_control.types.registry_arn.RegistryArn"
    """<p>The Amazon Resource Name (ARN) of the parent registry that owns the record.</p>"""
    record_arn: (
        "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn"
    )
    """<p>The Amazon Resource Name (ARN) of the registry record.</p>"""
    record_id: "capo_agent_registry_control.types.registry_record_id.RegistryRecordId"
    """<p>The unique identifier of the registry record.</p>"""
    name: "capo_agent_registry_control.types.registry_record_name.RegistryRecordName"
    """<p>The name of the registry record. Names are unique within a registry.</p>"""
    display_name: NotRequired[
        "capo_agent_registry_control.types.registry_record_display_name.RegistryRecordDisplayName"
    ]
    """<p>The human-readable display name of the registry record.</p>"""
    description: NotRequired[
        "capo_agent_registry_control.types.description.Description"
    ]
    """<p>A description of the registry record.</p>"""
    record_type: "capo_agent_registry_control.types.record_type.RecordType"
    """<p>The type of the registry record, such as MCP, AGENT, SKILL, or CUSTOM.</p>"""
    descriptors: NotRequired[
        "capo_agent_registry_control.types.descriptors.Descriptors"
    ]
    """<p>The typed descriptors that define the content of the registry record. For a skill record with a skill package or a synchronized source, <code>skillMd.data</code> contains the SKILL.md that the registry took from the package or the source.</p>"""
    record_version: NotRequired[
        "capo_agent_registry_control.types.registry_record_version.RegistryRecordVersion"
    ]
    """<p>The version identifier of the registry record.</p>"""
    status: (
        "capo_agent_registry_control.types.registry_record_status.RegistryRecordStatus"
    )
    """<p>The lifecycle status of the registry record.</p>"""
    created_at: "capo_agent_registry_control.types.date_timestamp.DateTimestamp"
    """<p>The timestamp when the registry record was created.</p>"""
    updated_at: "capo_agent_registry_control.types.date_timestamp.DateTimestamp"
    """<p>The timestamp when the registry record was last updated.</p>"""
    status_reason: NotRequired["str"]
    """<p>The reason for the current status. Typically populated when the status indicates a failure state.</p>"""
    provenance: NotRequired[
        "capo_agent_registry_control.types.provenance_list.ProvenanceList"
    ]
    """<p>The provenance lineage entries for the registry record. Populated for records created by auto-detection; each entry identifies the upstream source that the record was detected from.</p>"""
    created_by_auto_detection: NotRequired["bool"]
    """<p>Specifies whether the registry record was created by auto-detection. <code>true</code> indicates the record was automatically created by the service based on the registry's auto-detection configuration; <code>false</code> indicates the record was created through a control-plane API call.</p>"""
    created_by: NotRequired[
        "capo_agent_registry_control.types.creator_account_id.CreatorAccountId"
    ]
    """<p>The ID of the Amazon Web Services account that created the registry record.</p>"""
    custom_metadata: NotRequired[
        "capo_agent_registry_control.types.custom_metadata_document.CustomMetadataDocument"
    ]
    """<p>The custom metadata attached to this registry record. Values are strings (maximum 128 characters) or booleans.</p>"""
    custom_metadata_schema_compliance_status: NotRequired[
        "capo_agent_registry_control.types.custom_metadata_schema_compliance_status.CustomMetadataSchemaComplianceStatus"
    ]
    """<p>Indicates whether this record's custom metadata conforms to the registry's current schema. This status is computed at read time against the latest schema.</p>"""
    quarantine_status: NotRequired[
        "capo_agent_registry_control.types.quarantine_status.QuarantineStatus"
    ]
    """<p>The quarantine status of the workload that the record describes. Absent when the workload is not quarantined.</p>"""
    quarantined_by: NotRequired[
        "capo_agent_registry_control.types.quarantine_actor_account_id.QuarantineActorAccountId"
    ]
    """<p>The Amazon Web Services account ID that quarantined the workload.</p>"""
    quarantined_at: NotRequired[
        "capo_agent_registry_control.types.date_timestamp.DateTimestamp"
    ]
    """<p>The timestamp when the workload was quarantined.</p>"""
    quarantine_reason: NotRequired[
        "capo_agent_registry_control.types.quarantine_action_reason.QuarantineActionReason"
    ]
    """<p>The reason that the account in <code>quarantinedBy</code> gave for the quarantine.</p>"""
    publisher_association: NotRequired[
        "capo_agent_registry_control.types.registry_record_publisher_association.RegistryRecordPublisherAssociation"
    ]
    """<p>The association between the registry record and a publisher. Present only when the registry record is associated with a publisher.</p>"""
    artifact: NotRequired[
        "capo_agent_registry_control.types.registry_record_artifact_download.RegistryRecordArtifactDownload"
    ]
    """<p>The skill package of the record's latest revision, including a revision in <code>DRAFT</code> or <code>PENDING_APPROVAL</code> status, as a download URL and a SHA-256 checksum. While an update of the record is in progress or after it fails, this is the last package that passed validation, unless the update switches between an uploaded package and a synchronized one: then it is absent until the update succeeds. Absent while the record is being created or after its creation fails, and when the record has no package, for example when its content is inline or it synchronizes only SKILL.md.</p>"""
    synchronized_source: NotRequired[
        "capo_agent_registry_control.types.registry_record_synchronized_source.RegistryRecordSynchronizedSource"
    ]
    """<p>The source that the registry last synchronized the record's skill content from, including when the registry read the source and which version it read. Absent until the first successful synchronization, and after an update replaces the synchronized content, for example with an uploaded package. A failed synchronization leaves this member unchanged. After you change the source, this member shows the previous source until the registry successfully synchronizes from the new source.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRegistryRecordResponse) -> dict:
    out: dict = {}
    out["registryArn"] = value["registry_arn"]
    out["recordArn"] = value["record_arn"]
    out["recordId"] = value["record_id"]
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
    if "record_version" in value:
        out["recordVersion"] = value["record_version"]
    import capo_agent_registry_control.types.registry_record_status

    out["status"] = (
        capo_agent_registry_control.types.registry_record_status.serialize_json(
            value["status"]
        )
    )
    import capo_agent_registry_control.types.date_timestamp

    out["createdAt"] = capo_agent_registry_control.types.date_timestamp.serialize_json(
        value["created_at"]
    )
    import capo_agent_registry_control.types.date_timestamp

    out["updatedAt"] = capo_agent_registry_control.types.date_timestamp.serialize_json(
        value["updated_at"]
    )
    if "status_reason" in value:
        out["statusReason"] = value["status_reason"]
    if "provenance" in value:
        import capo_agent_registry_control.types.provenance_list

        out["provenance"] = (
            capo_agent_registry_control.types.provenance_list.serialize_json(
                value["provenance"]
            )
        )
    if "created_by_auto_detection" in value:
        out["createdByAutoDetection"] = value["created_by_auto_detection"]
    if "created_by" in value:
        out["createdBy"] = value["created_by"]
    if "custom_metadata" in value:
        out["customMetadata"] = value["custom_metadata"]
    if "custom_metadata_schema_compliance_status" in value:
        import capo_agent_registry_control.types.custom_metadata_schema_compliance_status

        out["customMetadataSchemaComplianceStatus"] = (
            capo_agent_registry_control.types.custom_metadata_schema_compliance_status.serialize_json(
                value["custom_metadata_schema_compliance_status"]
            )
        )
    if "quarantine_status" in value:
        import capo_agent_registry_control.types.quarantine_status

        out["quarantineStatus"] = (
            capo_agent_registry_control.types.quarantine_status.serialize_json(
                value["quarantine_status"]
            )
        )
    if "quarantined_by" in value:
        out["quarantinedBy"] = value["quarantined_by"]
    if "quarantined_at" in value:
        import capo_agent_registry_control.types.date_timestamp

        out["quarantinedAt"] = (
            capo_agent_registry_control.types.date_timestamp.serialize_json(
                value["quarantined_at"]
            )
        )
    if "quarantine_reason" in value:
        out["quarantineReason"] = value["quarantine_reason"]
    if "publisher_association" in value:
        import capo_agent_registry_control.types.registry_record_publisher_association

        out["publisherAssociation"] = (
            capo_agent_registry_control.types.registry_record_publisher_association.serialize_json(
                value["publisher_association"]
            )
        )
    if "artifact" in value:
        import capo_agent_registry_control.types.registry_record_artifact_download

        out["artifact"] = (
            capo_agent_registry_control.types.registry_record_artifact_download.serialize_json(
                value["artifact"]
            )
        )
    if "synchronized_source" in value:
        import capo_agent_registry_control.types.registry_record_synchronized_source

        out["synchronizedSource"] = (
            capo_agent_registry_control.types.registry_record_synchronized_source.serialize_json(
                value["synchronized_source"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetRegistryRecordResponse:
    out: GetRegistryRecordResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryArn") is not None:
        out["registry_arn"] = data["registryArn"]
    else:
        out["registry_arn"] = ""
    if data.get("recordArn") is not None:
        out["record_arn"] = data["recordArn"]
    else:
        out["record_arn"] = ""
    if data.get("recordId") is not None:
        out["record_id"] = data["recordId"]
    else:
        out["record_id"] = ""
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
    if data.get("recordVersion") is not None:
        out["record_version"] = data["recordVersion"]
    if data.get("status") is not None:
        import capo_agent_registry_control.types.registry_record_status

        out["status"] = (
            capo_agent_registry_control.types.registry_record_status.deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_agent_registry_control.types.registry_record_status.RegistryRecordStatus",
            "",
        )
    if data.get("createdAt") is not None:
        import capo_agent_registry_control.types.date_timestamp

        out["created_at"] = (
            capo_agent_registry_control.types.date_timestamp.deserialize_json(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_agent_registry_control.types.date_timestamp

        out["updated_at"] = (
            capo_agent_registry_control.types.date_timestamp.deserialize_json(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("provenance") is not None:
        import capo_agent_registry_control.types.provenance_list

        out["provenance"] = (
            capo_agent_registry_control.types.provenance_list.deserialize_json(
                data["provenance"]
            )
        )
    if data.get("createdByAutoDetection") is not None:
        out["created_by_auto_detection"] = data["createdByAutoDetection"]
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("customMetadata") is not None:
        out["custom_metadata"] = data["customMetadata"]
    if data.get("customMetadataSchemaComplianceStatus") is not None:
        import capo_agent_registry_control.types.custom_metadata_schema_compliance_status

        out["custom_metadata_schema_compliance_status"] = (
            capo_agent_registry_control.types.custom_metadata_schema_compliance_status.deserialize_json(
                data["customMetadataSchemaComplianceStatus"]
            )
        )
    if data.get("quarantineStatus") is not None:
        import capo_agent_registry_control.types.quarantine_status

        out["quarantine_status"] = (
            capo_agent_registry_control.types.quarantine_status.deserialize_json(
                data["quarantineStatus"]
            )
        )
    if data.get("quarantinedBy") is not None:
        out["quarantined_by"] = data["quarantinedBy"]
    if data.get("quarantinedAt") is not None:
        import capo_agent_registry_control.types.date_timestamp

        out["quarantined_at"] = (
            capo_agent_registry_control.types.date_timestamp.deserialize_json(
                data["quarantinedAt"]
            )
        )
    if data.get("quarantineReason") is not None:
        out["quarantine_reason"] = data["quarantineReason"]
    if data.get("publisherAssociation") is not None:
        import capo_agent_registry_control.types.registry_record_publisher_association

        out["publisher_association"] = (
            capo_agent_registry_control.types.registry_record_publisher_association.deserialize_json(
                data["publisherAssociation"]
            )
        )
    if data.get("artifact") is not None:
        import capo_agent_registry_control.types.registry_record_artifact_download

        out["artifact"] = (
            capo_agent_registry_control.types.registry_record_artifact_download.deserialize_json(
                data["artifact"]
            )
        )
    if data.get("synchronizedSource") is not None:
        import capo_agent_registry_control.types.registry_record_synchronized_source

        out["synchronized_source"] = (
            capo_agent_registry_control.types.registry_record_synchronized_source.deserialize_json(
                data["synchronizedSource"]
            )
        )
    return out


def redact_sensitive(value: GetRegistryRecordResponse) -> dict[str, Any]:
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
    if "custom_metadata" in value:
        out["custom_metadata"] = "*** Sensitive Data Redacted ***"
    if "quarantine_reason" in value:
        out["quarantine_reason"] = "*** Sensitive Data Redacted ***"
    if "publisher_association" in value:
        import capo_agent_registry_control.types.registry_record_publisher_association

        out["publisher_association"] = (
            capo_agent_registry_control.types.registry_record_publisher_association.redact_sensitive(
                value["publisher_association"]
            )
        )
    if "artifact" in value:
        import capo_agent_registry_control.types.registry_record_artifact_download

        out["artifact"] = (
            capo_agent_registry_control.types.registry_record_artifact_download.redact_sensitive(
                value["artifact"]
            )
        )
    if "synchronized_source" in value:
        import capo_agent_registry_control.types.registry_record_synchronized_source

        out["synchronized_source"] = (
            capo_agent_registry_control.types.registry_record_synchronized_source.redact_sensitive(
                value["synchronized_source"]
            )
        )
    return out
