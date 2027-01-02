"""Generated from Smithy shape ``com.amazonaws.auditmanager#AssessmentFramework``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.assessment_control_sets
    import capo_auditmanager.types.audit_manager_arn
    import capo_auditmanager.types.framework_metadata
    import capo_auditmanager.types.uuid


class AssessmentFramework(TypedDict, closed=True):
    id: NotRequired["capo_auditmanager.types.uuid.UUID"]
    """<p> The unique identifier for the framework. </p>"""
    arn: NotRequired["capo_auditmanager.types.audit_manager_arn.AuditManagerArn"]
    """<p> The Amazon Resource Name (ARN) of the framework. </p>"""
    metadata: NotRequired[
        "capo_auditmanager.types.framework_metadata.FrameworkMetadata"
    ]
    control_sets: NotRequired[
        "capo_auditmanager.types.assessment_control_sets.AssessmentControlSets"
    ]
    """<p> The control sets that are associated with the framework. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssessmentFramework:
    out: AssessmentFramework = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("metadata") is not None:
        import capo_auditmanager.types.framework_metadata

        out["metadata"] = capo_auditmanager.types.framework_metadata._deserialize_json(
            data["metadata"]
        )
    if data.get("controlSets") is not None:
        import capo_auditmanager.types.assessment_control_sets

        out["control_sets"] = (
            capo_auditmanager.types.assessment_control_sets._deserialize_json(
                data["controlSets"]
            )
        )
    return out
