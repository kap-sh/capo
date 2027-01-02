"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ScoringSignals``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.failure_mode_assessment_signals
    import capo_resiliencehubv2.types.resilience_testing_signals


class ScoringSignals(TypedDict, closed=True):
    failure_mode_assessment: NotRequired[
        "capo_resiliencehubv2.types.failure_mode_assessment_signals.FailureModeAssessmentSignals"
    ]
    """<p>The settings of the signals that use failure mode assessment results.</p>"""
    resilience_testing: NotRequired[
        "capo_resiliencehubv2.types.resilience_testing_signals.ResilienceTestingSignals"
    ]
    """<p>The settings of the signals that use resilience test results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ScoringSignals) -> dict:
    out: dict = {}
    if "failure_mode_assessment" in value:
        import capo_resiliencehubv2.types.failure_mode_assessment_signals

        out["failureModeAssessment"] = (
            capo_resiliencehubv2.types.failure_mode_assessment_signals._serialize_json(
                value["failure_mode_assessment"]
            )
        )
    if "resilience_testing" in value:
        import capo_resiliencehubv2.types.resilience_testing_signals

        out["resilienceTesting"] = (
            capo_resiliencehubv2.types.resilience_testing_signals._serialize_json(
                value["resilience_testing"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ScoringSignals:
    out: ScoringSignals = {}  # type: ignore[typeddict-item]
    if data.get("failureModeAssessment") is not None:
        import capo_resiliencehubv2.types.failure_mode_assessment_signals

        out["failure_mode_assessment"] = (
            capo_resiliencehubv2.types.failure_mode_assessment_signals._deserialize_json(
                data["failureModeAssessment"]
            )
        )
    if data.get("resilienceTesting") is not None:
        import capo_resiliencehubv2.types.resilience_testing_signals

        out["resilience_testing"] = (
            capo_resiliencehubv2.types.resilience_testing_signals._deserialize_json(
                data["resilienceTesting"]
            )
        )
    return out
