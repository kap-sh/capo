"""Generated from Smithy shape ``com.amazonaws.assurance#EvidenceSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.connection_type
    import capo_assurance.types.control_reference_detail_list
    import capo_assurance.types.evidence_purpose
    import capo_assurance.types.evidence_status
    import capo_assurance.types.evidence_title
    import capo_assurance.types.link_mode
    import capo_assurance.types.project_name


class EvidenceSummary(TypedDict, closed=True):
    evidence_id: "str"
    """<p>The unique identifier of the evidence item.</p>"""
    version: "int"
    """<p>The version number of the evidence.</p>"""
    title: "capo_assurance.types.evidence_title.EvidenceTitle"
    """<p>The human-readable title of the evidence.</p>"""
    project: NotRequired["capo_assurance.types.project_name.ProjectName"]
    """<p>The name of the project.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the evidence was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the evidence was last updated.</p>"""
    status: NotRequired["capo_assurance.types.evidence_status.EvidenceStatus"]
    """<p>The current status of the evidence item.</p>"""
    linked_controls: NotRequired[
        "capo_assurance.types.control_reference_detail_list.ControlReferenceDetailList"
    ]
    """<p>The controls this evidence is linked to.</p>"""
    uploaded_by: NotRequired["str"]
    """<p>The principal that supplied this evidence.</p>"""
    connection_type: NotRequired["capo_assurance.types.connection_type.ConnectionType"]
    """<p>The environment connection type used to read this reference evidence. Absent for direct uploads.</p>"""
    link_mode: NotRequired["capo_assurance.types.link_mode.LinkMode"]
    """<p>The auto-linking mode in effect for the evidence. AWS Assurance sets it when you add the evidence, or sets it to <code>AUTO</code> when you start a new analysis with <code>UpdateEvidence</code>.</p>"""
    purpose: NotRequired["capo_assurance.types.evidence_purpose.EvidencePurpose"]
    """<p>What the evidence is for. AWS Assurance sets the purpose when you add the evidence.</p>"""
    last_auto_analysis_started_at: NotRequired["datetime.datetime"]
    """<p>The time when the most recent automatic linking analysis of this evidence version started. For the result, see <code>status</code>. This field is absent if no analysis of this version has started.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EvidenceSummary) -> dict:
    out: dict = {}
    out["evidenceId"] = value["evidence_id"]
    out["version"] = value["version"]
    out["title"] = value["title"]
    if "project" in value:
        out["project"] = value["project"]
    if "created_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["createdAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["updatedAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["updated_at"]
        )
    if "status" in value:
        import capo_assurance.types.evidence_status

        out["status"] = capo_assurance.types.evidence_status.serialize_cbor(
            value["status"]
        )
    if "linked_controls" in value:
        import capo_assurance.types.control_reference_detail_list

        out["linkedControls"] = (
            capo_assurance.types.control_reference_detail_list.serialize_cbor(
                value["linked_controls"]
            )
        )
    if "uploaded_by" in value:
        out["uploadedBy"] = value["uploaded_by"]
    if "connection_type" in value:
        import capo_assurance.types.connection_type

        out["connectionType"] = capo_assurance.types.connection_type.serialize_cbor(
            value["connection_type"]
        )
    if "link_mode" in value:
        import capo_assurance.types.link_mode

        out["linkMode"] = capo_assurance.types.link_mode.serialize_cbor(
            value["link_mode"]
        )
    if "purpose" in value:
        import capo_assurance.types.evidence_purpose

        out["purpose"] = capo_assurance.types.evidence_purpose.serialize_cbor(
            value["purpose"]
        )
    if "last_auto_analysis_started_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["lastAutoAnalysisStartedAt"] = (
            capo_assurance.types._prelude.timestamp.serialize_cbor(
                value["last_auto_analysis_started_at"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> EvidenceSummary:
    out: EvidenceSummary = {}  # type: ignore[typeddict-item]
    if data.get("evidenceId") is not None:
        out["evidence_id"] = data["evidenceId"]
    else:
        out["evidence_id"] = ""
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = 0
    if data.get("title") is not None:
        out["title"] = data["title"]
    else:
        out["title"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    if data.get("createdAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["created_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["updated_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    if data.get("status") is not None:
        import capo_assurance.types.evidence_status

        out["status"] = capo_assurance.types.evidence_status.deserialize_cbor(
            data["status"]
        )
    if data.get("linkedControls") is not None:
        import capo_assurance.types.control_reference_detail_list

        out["linked_controls"] = (
            capo_assurance.types.control_reference_detail_list.deserialize_cbor(
                data["linkedControls"]
            )
        )
    if data.get("uploadedBy") is not None:
        out["uploaded_by"] = data["uploadedBy"]
    if data.get("connectionType") is not None:
        import capo_assurance.types.connection_type

        out["connection_type"] = capo_assurance.types.connection_type.deserialize_cbor(
            data["connectionType"]
        )
    if data.get("linkMode") is not None:
        import capo_assurance.types.link_mode

        out["link_mode"] = capo_assurance.types.link_mode.deserialize_cbor(
            data["linkMode"]
        )
    if data.get("purpose") is not None:
        import capo_assurance.types.evidence_purpose

        out["purpose"] = capo_assurance.types.evidence_purpose.deserialize_cbor(
            data["purpose"]
        )
    if data.get("lastAutoAnalysisStartedAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["last_auto_analysis_started_at"] = (
            capo_assurance.types._prelude.timestamp.deserialize_cbor(
                data["lastAutoAnalysisStartedAt"]
            )
        )
    return out


def redact_sensitive(value: EvidenceSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "title" in value:
        out["title"] = "*** Sensitive Data Redacted ***"
    return out
