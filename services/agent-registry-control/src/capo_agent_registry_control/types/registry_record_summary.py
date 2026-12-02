"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RegistryRecordSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.creator_account_id
    import capo_agent_registry_control.types.custom_metadata_schema_compliance_status
    import capo_agent_registry_control.types.date_timestamp
    import capo_agent_registry_control.types.description
    import capo_agent_registry_control.types.provenance_summary_list
    import capo_agent_registry_control.types.quarantine_status
    import capo_agent_registry_control.types.record_type
    import capo_agent_registry_control.types.registry_arn
    import capo_agent_registry_control.types.registry_record_arn
    import capo_agent_registry_control.types.registry_record_display_name
    import capo_agent_registry_control.types.registry_record_id
    import capo_agent_registry_control.types.registry_record_name
    import capo_agent_registry_control.types.registry_record_publisher_association
    import capo_agent_registry_control.types.registry_record_status
    import capo_agent_registry_control.types.registry_record_version


class RegistryRecordSummary(TypedDict, closed=True):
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
    record_version: "capo_agent_registry_control.types.registry_record_version.RegistryRecordVersion"
    """<p>The version identifier of the registry record.</p>"""
    status: (
        "capo_agent_registry_control.types.registry_record_status.RegistryRecordStatus"
    )
    """<p>The lifecycle status of the registry record.</p>"""
    created_at: "capo_agent_registry_control.types.date_timestamp.DateTimestamp"
    """<p>The timestamp when the registry record was created.</p>"""
    updated_at: "capo_agent_registry_control.types.date_timestamp.DateTimestamp"
    """<p>The timestamp when the registry record was last updated.</p>"""
    created_by_auto_detection: NotRequired["bool"]
    """<p>Specifies whether the registry record was created by auto-detection. <code>true</code> indicates the record was automatically created by the service based on the registry's auto-detection configuration; <code>false</code> indicates the record was created through a control-plane API call.</p>"""
    created_by: NotRequired[
        "capo_agent_registry_control.types.creator_account_id.CreatorAccountId"
    ]
    """<p>The ID of the Amazon Web Services account that created the registry record.</p>"""
    provenance_summary_list: NotRequired[
        "capo_agent_registry_control.types.provenance_summary_list.ProvenanceSummaryList"
    ]
    """<p>The condensed provenance lineage for the registry record. Each entry contains the source relation, source identifier, and source type of an auto-detection lineage entry. Populated for records created by auto-detection.</p>"""
    publisher_association: NotRequired[
        "capo_agent_registry_control.types.registry_record_publisher_association.RegistryRecordPublisherAssociation"
    ]
    """<p>The association between the registry record and a publisher. Present only when the registry record is associated with a publisher.</p>"""
    custom_metadata_schema_compliance_status: NotRequired[
        "capo_agent_registry_control.types.custom_metadata_schema_compliance_status.CustomMetadataSchemaComplianceStatus"
    ]
    """<p>Indicates whether this record's custom metadata conforms to the registry's current schema.</p>"""
    quarantine_status: NotRequired[
        "capo_agent_registry_control.types.quarantine_status.QuarantineStatus"
    ]
    """<p>The quarantine status of the workload that the record describes. Absent when the workload is not quarantined.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RegistryRecordSummary) -> dict:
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
    if "created_by_auto_detection" in value:
        out["createdByAutoDetection"] = value["created_by_auto_detection"]
    if "created_by" in value:
        out["createdBy"] = value["created_by"]
    if "provenance_summary_list" in value:
        import capo_agent_registry_control.types.provenance_summary_list

        out["provenanceSummaryList"] = (
            capo_agent_registry_control.types.provenance_summary_list.serialize_json(
                value["provenance_summary_list"]
            )
        )
    if "publisher_association" in value:
        import capo_agent_registry_control.types.registry_record_publisher_association

        out["publisherAssociation"] = (
            capo_agent_registry_control.types.registry_record_publisher_association.serialize_json(
                value["publisher_association"]
            )
        )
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
    return out


def deserialize_json(data: dict) -> RegistryRecordSummary:
    out: RegistryRecordSummary = {}  # type: ignore[typeddict-item]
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
    if data.get("recordVersion") is not None:
        out["record_version"] = data["recordVersion"]
    else:
        out["record_version"] = ""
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
    if data.get("createdByAutoDetection") is not None:
        out["created_by_auto_detection"] = data["createdByAutoDetection"]
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("provenanceSummaryList") is not None:
        import capo_agent_registry_control.types.provenance_summary_list

        out["provenance_summary_list"] = (
            capo_agent_registry_control.types.provenance_summary_list.deserialize_json(
                data["provenanceSummaryList"]
            )
        )
    if data.get("publisherAssociation") is not None:
        import capo_agent_registry_control.types.registry_record_publisher_association

        out["publisher_association"] = (
            capo_agent_registry_control.types.registry_record_publisher_association.deserialize_json(
                data["publisherAssociation"]
            )
        )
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
    return out


def redact_sensitive(value: RegistryRecordSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "publisher_association" in value:
        import capo_agent_registry_control.types.registry_record_publisher_association

        out["publisher_association"] = (
            capo_agent_registry_control.types.registry_record_publisher_association.redact_sensitive(
                value["publisher_association"]
            )
        )
    return out
