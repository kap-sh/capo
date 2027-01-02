"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#FailureModeAssessmentSignals``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.failure_mode_assessment_recency_signal
    import capo_resiliencehubv2.types.failure_mode_finding_resolution_rate_signal
    import capo_resiliencehubv2.types.failure_mode_finding_severity_signal
    import capo_resiliencehubv2.types.policy_achievability_signal


class FailureModeAssessmentSignals(TypedDict, closed=True):
    failure_mode_finding_severity: NotRequired[
        "capo_resiliencehubv2.types.failure_mode_finding_severity_signal.FailureModeFindingSeveritySignal"
    ]
    """<p>The settings of the failure mode finding severity signal.</p>"""
    failure_mode_finding_resolution_rate: NotRequired[
        "capo_resiliencehubv2.types.failure_mode_finding_resolution_rate_signal.FailureModeFindingResolutionRateSignal"
    ]
    """<p>The settings of the failure mode finding resolution rate signal.</p>"""
    policy_achievability: NotRequired[
        "capo_resiliencehubv2.types.policy_achievability_signal.PolicyAchievabilitySignal"
    ]
    """<p>The settings of the policy achievability signal.</p>"""
    failure_mode_assessment_recency: NotRequired[
        "capo_resiliencehubv2.types.failure_mode_assessment_recency_signal.FailureModeAssessmentRecencySignal"
    ]
    """<p>The settings of the failure mode assessment recency signal.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FailureModeAssessmentSignals) -> dict:
    out: dict = {}
    if "failure_mode_finding_severity" in value:
        import capo_resiliencehubv2.types.failure_mode_finding_severity_signal

        out["failureModeFindingSeverity"] = (
            capo_resiliencehubv2.types.failure_mode_finding_severity_signal._serialize_json(
                value["failure_mode_finding_severity"]
            )
        )
    if "failure_mode_finding_resolution_rate" in value:
        import capo_resiliencehubv2.types.failure_mode_finding_resolution_rate_signal

        out["failureModeFindingResolutionRate"] = (
            capo_resiliencehubv2.types.failure_mode_finding_resolution_rate_signal._serialize_json(
                value["failure_mode_finding_resolution_rate"]
            )
        )
    if "policy_achievability" in value:
        import capo_resiliencehubv2.types.policy_achievability_signal

        out["policyAchievability"] = (
            capo_resiliencehubv2.types.policy_achievability_signal._serialize_json(
                value["policy_achievability"]
            )
        )
    if "failure_mode_assessment_recency" in value:
        import capo_resiliencehubv2.types.failure_mode_assessment_recency_signal

        out["failureModeAssessmentRecency"] = (
            capo_resiliencehubv2.types.failure_mode_assessment_recency_signal._serialize_json(
                value["failure_mode_assessment_recency"]
            )
        )
    return out


def _deserialize_json(data: dict) -> FailureModeAssessmentSignals:
    out: FailureModeAssessmentSignals = {}  # type: ignore[typeddict-item]
    if data.get("failureModeFindingSeverity") is not None:
        import capo_resiliencehubv2.types.failure_mode_finding_severity_signal

        out["failure_mode_finding_severity"] = (
            capo_resiliencehubv2.types.failure_mode_finding_severity_signal._deserialize_json(
                data["failureModeFindingSeverity"]
            )
        )
    if data.get("failureModeFindingResolutionRate") is not None:
        import capo_resiliencehubv2.types.failure_mode_finding_resolution_rate_signal

        out["failure_mode_finding_resolution_rate"] = (
            capo_resiliencehubv2.types.failure_mode_finding_resolution_rate_signal._deserialize_json(
                data["failureModeFindingResolutionRate"]
            )
        )
    if data.get("policyAchievability") is not None:
        import capo_resiliencehubv2.types.policy_achievability_signal

        out["policy_achievability"] = (
            capo_resiliencehubv2.types.policy_achievability_signal._deserialize_json(
                data["policyAchievability"]
            )
        )
    if data.get("failureModeAssessmentRecency") is not None:
        import capo_resiliencehubv2.types.failure_mode_assessment_recency_signal

        out["failure_mode_assessment_recency"] = (
            capo_resiliencehubv2.types.failure_mode_assessment_recency_signal._deserialize_json(
                data["failureModeAssessmentRecency"]
            )
        )
    return out
