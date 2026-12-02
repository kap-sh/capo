"""Generated from Smithy shape ``com.amazonaws.assurance#GetAssessmentOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.assessment_id
    import capo_assurance.types.assessment_result
    import capo_assurance.types.assessment_status
    import capo_assurance.types.assessment_trigger
    import capo_assurance.types.control_id
    import capo_assurance.types.environment_id
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.organization_summary
    import capo_assurance.types.project_name


class GetAssessmentOutput(TypedDict, closed=True):
    assessment_id: "capo_assurance.types.assessment_id.AssessmentId"
    """<p>The identifier of the assessment.</p>"""
    environment: "capo_assurance.types.environment_id.EnvironmentId"
    """<p>The name of the governance environment the assessment belongs to.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the compliance framework.</p>"""
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    status: "capo_assurance.types.assessment_status.AssessmentStatus"
    """<p>The canonical state of the assessment.</p>"""
    result: NotRequired["capo_assurance.types.assessment_result.AssessmentResult"]
    """<p>The detailed result of the assessment.</p>"""
    outcome_percentage: NotRequired["float"]
    """<p>The numeric percentage score of the assessment outcome.</p>"""
    context: NotRequired["str"]
    """<p>The optional user-provided context or guidance for the assessment evaluation.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the assessment was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The timestamp when the assessment was last updated.</p>"""
    organization_summary: NotRequired[
        "capo_assurance.types.organization_summary.OrganizationSummary"
    ]
    """<p>A summary of the assessment across an organization. While the assessment is IN_PROGRESS, <code>totalAccounts</code> and <code>evaluatedAccounts</code> report progress; the full summary is available once the assessment finalizes. Omitted for single-account assessments.</p>"""
    trigger: NotRequired["capo_assurance.types.assessment_trigger.AssessmentTrigger"]
    """<p>The event that started the assessment. The <code>trigger</code> field of the <code>StartAssessment</code> event in your AWS CloudTrail logs has the same value.</p> <ul> <li> <p> <code>SCHEDULE</code> – The framework's assessment schedule.</p> </li> <li> <p> <code>DETECTED_CHANGE</code> – A relevant change to your resources.</p> </li> <li> <p> <code>USER_ACTION</code> – A <code>StartAssessment</code> call.</p> </li> </ul> <p>This field is empty for assessments that ran before this value was available, or if the value isn't available for your account.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetAssessmentOutput) -> dict:
    out: dict = {}
    out["assessmentId"] = value["assessment_id"]
    out["environment"] = value["environment"]
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    out["project"] = value["project"]
    import capo_assurance.types.assessment_status

    out["status"] = capo_assurance.types.assessment_status.serialize_cbor(
        value["status"]
    )
    if "result" in value:
        out["result"] = value["result"]
    if "outcome_percentage" in value:
        out["outcomePercentage"] = value["outcome_percentage"]
    if "context" in value:
        out["context"] = value["context"]
    import capo_assurance.types._prelude.timestamp

    out["createdAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    import capo_assurance.types._prelude.timestamp

    out["updatedAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    if "organization_summary" in value:
        import capo_assurance.types.organization_summary

        out["organizationSummary"] = (
            capo_assurance.types.organization_summary.serialize_cbor(
                value["organization_summary"]
            )
        )
    if "trigger" in value:
        import capo_assurance.types.assessment_trigger

        out["trigger"] = capo_assurance.types.assessment_trigger.serialize_cbor(
            value["trigger"]
        )
    return out


def deserialize_cbor(data: dict) -> GetAssessmentOutput:
    out: GetAssessmentOutput = {}  # type: ignore[typeddict-item]
    if data.get("assessmentId") is not None:
        out["assessment_id"] = data["assessmentId"]
    else:
        out["assessment_id"] = ""
    if data.get("environment") is not None:
        out["environment"] = data["environment"]
    else:
        out["environment"] = ""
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
    else:
        import typing

        out["status"] = typing.cast(
            "capo_assurance.types.assessment_status.AssessmentStatus", ""
        )
    if data.get("result") is not None:
        out["result"] = data["result"]
    if data.get("outcomePercentage") is not None:
        out["outcome_percentage"] = float(data["outcomePercentage"])
    if data.get("context") is not None:
        out["context"] = data["context"]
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
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("organizationSummary") is not None:
        import capo_assurance.types.organization_summary

        out["organization_summary"] = (
            capo_assurance.types.organization_summary.deserialize_cbor(
                data["organizationSummary"]
            )
        )
    if data.get("trigger") is not None:
        import capo_assurance.types.assessment_trigger

        out["trigger"] = capo_assurance.types.assessment_trigger.deserialize_cbor(
            data["trigger"]
        )
    return out


def redact_sensitive(value: GetAssessmentOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "result" in value:
        out["result"] = "*** Sensitive Data Redacted ***"
    if "organization_summary" in value:
        import capo_assurance.types.organization_summary

        out["organization_summary"] = (
            capo_assurance.types.organization_summary.redact_sensitive(
                value["organization_summary"]
            )
        )
    return out
