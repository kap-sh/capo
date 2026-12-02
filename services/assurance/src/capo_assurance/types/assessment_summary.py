"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.assessment_id
    import capo_assurance.types.assessment_status
    import capo_assurance.types.assessment_trigger
    import capo_assurance.types.control_id
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.project_name


class AssessmentSummary(TypedDict, closed=True):
    assessment_id: "capo_assurance.types.assessment_id.AssessmentId"
    """<p>The identifier of the assessment.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the compliance framework.</p>"""
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    status: NotRequired["capo_assurance.types.assessment_status.AssessmentStatus"]
    """<p>The canonical state of the assessment.</p>"""
    outcome_percentage: NotRequired["float"]
    """<p>The numeric percentage score of the assessment outcome.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the assessment was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the assessment was last updated.</p>"""
    trigger: NotRequired["capo_assurance.types.assessment_trigger.AssessmentTrigger"]
    """<p>The event that started the assessment: <code>SCHEDULE</code>, <code>DETECTED_CHANGE</code>, or <code>USER_ACTION</code>. This field is empty for assessments that ran before this value was available, or if the value isn't available for your account.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssessmentSummary) -> dict:
    out: dict = {}
    out["assessmentId"] = value["assessment_id"]
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    out["project"] = value["project"]
    if "status" in value:
        import capo_assurance.types.assessment_status

        out["status"] = capo_assurance.types.assessment_status.serialize_cbor(
            value["status"]
        )
    if "outcome_percentage" in value:
        out["outcomePercentage"] = value["outcome_percentage"]
    import capo_assurance.types._prelude.timestamp

    out["createdAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    if "updated_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["updatedAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["updated_at"]
        )
    if "trigger" in value:
        import capo_assurance.types.assessment_trigger

        out["trigger"] = capo_assurance.types.assessment_trigger.serialize_cbor(
            value["trigger"]
        )
    return out


def deserialize_cbor(data: dict) -> AssessmentSummary:
    out: AssessmentSummary = {}  # type: ignore[typeddict-item]
    if data.get("assessmentId") is not None:
        out["assessment_id"] = data["assessmentId"]
    else:
        out["assessment_id"] = ""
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
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    if data.get("status") is not None:
        import capo_assurance.types.assessment_status

        out["status"] = capo_assurance.types.assessment_status.deserialize_cbor(
            data["status"]
        )
    if data.get("outcomePercentage") is not None:
        out["outcome_percentage"] = float(data["outcomePercentage"])
    if data.get("createdAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["created_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["updated_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    if data.get("trigger") is not None:
        import capo_assurance.types.assessment_trigger

        out["trigger"] = capo_assurance.types.assessment_trigger.deserialize_cbor(
            data["trigger"]
        )
    return out
