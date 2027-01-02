"""Generated from Smithy shape ``com.amazonaws.assurance#GetControlStatusOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.assessment_id
    import capo_assurance.types.assessment_status
    import capo_assurance.types.compliance_status
    import capo_assurance.types.control_id
    import capo_assurance.types.requirement_status_list
    import capo_assurance.types.status_override


class GetControlStatusOutput(TypedDict, closed=True):
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The identifier of the control.</p>"""
    control_group_id: NotRequired["capo_assurance.types.control_id.ControlID"]
    """<p>The identifier of the control group that contains the control. Absent when the control isn't in a control group.</p>"""
    status: "capo_assurance.types.compliance_status.ComplianceStatus"
    """<p>The effective compliance status of the control. Valid values:</p> <ul> <li> <p> <code>COMPLIANT</code> or <code>NEEDS_ATTENTION</code> – Based on the compliance percentage that the most recent assessment calculated.</p> </li> <li> <p> <code>NOT_APPLICABLE</code> – The control, or every one of its requirements, is not applicable to the project.</p> </li> <li> <p> <code>NOT_ASSESSED</code> – The most recent assessment hasn't finished, ended in an error, or found no outcome for any applicable requirement.</p> </li> </ul>"""
    outcome_percentage: NotRequired["float"]
    """<p>The compliance percentage that the most recent assessment of the control calculated. A decision that you declare after that assessment doesn't change this value. The next assessment calculates a new percentage. Absent when <code>status</code> is <code>NOT_ASSESSED</code> or <code>NOT_APPLICABLE</code>.</p>"""
    applicable_requirement_count: "int"
    """<p>The number of the control's requirements that apply to the project.</p>"""
    excluded_requirement_count: "int"
    """<p>The number of the control's requirements whose status is <code>not_applicable</code>. The count includes requirements that you declare not applicable, directly or through the control. It also includes requirements that the assessment determines don't apply.</p>"""
    status_override: NotRequired["capo_assurance.types.status_override.StatusOverride"]
    """<p>The decision declared on the control itself. Absent when no decision is declared on the control. Decisions on individual requirements are returned in <code>requirementStatuses</code>.</p>"""
    last_assessment_id: NotRequired["capo_assurance.types.assessment_id.AssessmentId"]
    """<p>The identifier of the most recent assessment of the control in the project. Absent if no assessment has run for the control.</p>"""
    last_assessed_at: NotRequired["datetime.datetime"]
    """<p>The time when the most recent assessment of the control was last updated.</p>"""
    last_assessment_status: NotRequired[
        "capo_assurance.types.assessment_status.AssessmentStatus"
    ]
    """<p>The state of the most recent assessment of the control.</p>"""
    requirement_statuses: (
        "capo_assurance.types.requirement_status_list.RequirementStatusList"
    )
    """<p>The effective status of each of the control's requirements, including requirements that are not applicable.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetControlStatusOutput:
    out: GetControlStatusOutput = {}  # type: ignore[typeddict-item]
    if data.get("controlId") is not None:
        out["control_id"] = data["controlId"]
    else:
        out["control_id"] = ""
    if data.get("controlGroupId") is not None:
        out["control_group_id"] = data["controlGroupId"]
    if data.get("status") is not None:
        import capo_assurance.types.compliance_status

        out["status"] = capo_assurance.types.compliance_status._deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_assurance.types.compliance_status.ComplianceStatus", ""
        )
    if data.get("outcomePercentage") is not None:
        out["outcome_percentage"] = float(data["outcomePercentage"])
    if data.get("applicableRequirementCount") is not None:
        out["applicable_requirement_count"] = data["applicableRequirementCount"]
    else:
        out["applicable_requirement_count"] = 0
    if data.get("excludedRequirementCount") is not None:
        out["excluded_requirement_count"] = data["excludedRequirementCount"]
    else:
        out["excluded_requirement_count"] = 0
    if data.get("statusOverride") is not None:
        import capo_assurance.types.status_override

        out["status_override"] = capo_assurance.types.status_override._deserialize_cbor(
            data["statusOverride"]
        )
    if data.get("lastAssessmentId") is not None:
        out["last_assessment_id"] = data["lastAssessmentId"]
    if data.get("lastAssessedAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["last_assessed_at"] = (
            capo_assurance.types._prelude.timestamp._deserialize_cbor(
                data["lastAssessedAt"]
            )
        )
    if data.get("lastAssessmentStatus") is not None:
        import capo_assurance.types.assessment_status

        out["last_assessment_status"] = (
            capo_assurance.types.assessment_status._deserialize_cbor(
                data["lastAssessmentStatus"]
            )
        )
    if data.get("requirementStatuses") is not None:
        import capo_assurance.types.requirement_status_list

        out["requirement_statuses"] = (
            capo_assurance.types.requirement_status_list._deserialize_cbor(
                data["requirementStatuses"]
            )
        )
    else:
        out["requirement_statuses"] = []
    return out


def _redact_sensitive(value: GetControlStatusOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "status_override" in value:
        import capo_assurance.types.status_override

        out["status_override"] = capo_assurance.types.status_override._redact_sensitive(
            value["status_override"]
        )
    if "requirement_statuses" in value:
        import capo_assurance.types.requirement_status_list

        out["requirement_statuses"] = (
            capo_assurance.types.requirement_status_list._redact_sensitive(
                value["requirement_statuses"]
            )
        )
    return out
