"""Generated from Smithy shape ``com.amazonaws.assurance#GetAnnotationOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.annotation_notes
    import capo_assurance.types.assessment_id
    import capo_assurance.types.control_id
    import capo_assurance.types.environment_arn
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.project_name


class GetAnnotationOutput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the compliance framework.</p>"""
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>"""
    assessment_id: "capo_assurance.types.assessment_id.AssessmentId"
    """<p>The identifier of the assessment.</p>"""
    evidence_id: "str"
    """<p>The identifier of the evidence the annotation applies to.</p>"""
    evidence_version: "int"
    """<p>The version number of the evidence the annotation applies to.</p>"""
    notes: NotRequired["capo_assurance.types.annotation_notes.AnnotationNotes"]
    """<p>The free-text reviewer note attached to the evidence.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the annotation was created.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetAnnotationOutput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["project"] = value["project"]
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    out["assessmentId"] = value["assessment_id"]
    out["evidenceId"] = value["evidence_id"]
    out["evidenceVersion"] = value["evidence_version"]
    if "notes" in value:
        out["notes"] = value["notes"]
    if "created_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["createdAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["created_at"]
        )
    return out


def deserialize_cbor(data: dict) -> GetAnnotationOutput:
    out: GetAnnotationOutput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    else:
        out["framework"] = ""
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    else:
        out["framework_version"] = ""
    if data.get("controlId") is not None:
        out["control_id"] = data["controlId"]
    else:
        out["control_id"] = ""
    if data.get("assessmentId") is not None:
        out["assessment_id"] = data["assessmentId"]
    else:
        out["assessment_id"] = ""
    if data.get("evidenceId") is not None:
        out["evidence_id"] = data["evidenceId"]
    else:
        out["evidence_id"] = ""
    if data.get("evidenceVersion") is not None:
        out["evidence_version"] = data["evidenceVersion"]
    else:
        out["evidence_version"] = 0
    if data.get("notes") is not None:
        out["notes"] = data["notes"]
    if data.get("createdAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["created_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    return out


def redact_sensitive(value: GetAnnotationOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "notes" in value:
        out["notes"] = "*** Sensitive Data Redacted ***"
    return out
