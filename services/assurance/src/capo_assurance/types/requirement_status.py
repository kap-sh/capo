"""Generated from Smithy shape ``com.amazonaws.assurance#RequirementStatus``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.requirement_compliance_status
    import capo_assurance.types.requirement_description
    import capo_assurance.types.requirement_id
    import capo_assurance.types.requirement_rationale
    import capo_assurance.types.status_override
    import capo_assurance.types.task_id


class RequirementStatus(TypedDict, closed=True):
    requirement_id: "capo_assurance.types.requirement_id.RequirementId"
    """<p>The unique identifier of the requirement.</p>"""
    description: "capo_assurance.types.requirement_description.RequirementDescription"
    """<p>A description of the requirement.</p>"""
    status: (
        "capo_assurance.types.requirement_compliance_status.RequirementComplianceStatus"
    )
    """<p>The effective outcome of the requirement. The outcome is <code>not_applicable</code> when the requirement or its control is declared not applicable, or when the most recent assessment determined that the requirement doesn't apply. It's <code>unable_to_assess</code> when no assessment produced an outcome for the requirement.</p>"""
    status_override: NotRequired["capo_assurance.types.status_override.StatusOverride"]
    """<p>The decision declared directly on this requirement. Absent when no decision is declared on the requirement, including when the requirement is not applicable only because its control is declared not applicable.</p>"""
    rationale: NotRequired[
        "capo_assurance.types.requirement_rationale.RequirementRationale"
    ]
    """<p>The evaluator's explanation of the outcome from the most recent assessment.</p>"""
    task_id: NotRequired["capo_assurance.types.task_id.TaskId"]
    """<p>The identifier of the remediation task for this requirement in the project, when one exists. The task can be in any state, including <code>CANCELLED</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RequirementStatus) -> dict:
    out: dict = {}
    out["requirementId"] = value["requirement_id"]
    out["description"] = value["description"]
    import capo_assurance.types.requirement_compliance_status

    out["status"] = capo_assurance.types.requirement_compliance_status.serialize_cbor(
        value["status"]
    )
    if "status_override" in value:
        import capo_assurance.types.status_override

        out["statusOverride"] = capo_assurance.types.status_override.serialize_cbor(
            value["status_override"]
        )
    if "rationale" in value:
        out["rationale"] = value["rationale"]
    if "task_id" in value:
        out["taskId"] = value["task_id"]
    return out


def deserialize_cbor(data: dict) -> RequirementStatus:
    out: RequirementStatus = {}  # type: ignore[typeddict-item]
    if data.get("requirementId") is not None:
        out["requirement_id"] = data["requirementId"]
    else:
        out["requirement_id"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    else:
        out["description"] = ""
    if data.get("status") is not None:
        import capo_assurance.types.requirement_compliance_status

        out["status"] = (
            capo_assurance.types.requirement_compliance_status.deserialize_cbor(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_assurance.types.requirement_compliance_status.RequirementComplianceStatus",
            "",
        )
    if data.get("statusOverride") is not None:
        import capo_assurance.types.status_override

        out["status_override"] = capo_assurance.types.status_override.deserialize_cbor(
            data["statusOverride"]
        )
    if data.get("rationale") is not None:
        out["rationale"] = data["rationale"]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    return out


def redact_sensitive(value: RequirementStatus) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "status_override" in value:
        import capo_assurance.types.status_override

        out["status_override"] = capo_assurance.types.status_override.redact_sensitive(
            value["status_override"]
        )
    if "rationale" in value:
        out["rationale"] = "*** Sensitive Data Redacted ***"
    return out
