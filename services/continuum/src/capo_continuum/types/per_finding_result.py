"""Generated from Smithy shape ``com.amazonaws.continuum#PerFindingResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.exploitability_verdict
    import capo_continuum.types.finding_id
    import capo_continuum.types.flow_verdicts
    import capo_continuum.types.reasoning_steps
    import capo_continuum.types.validation_confidence
    import capo_continuum.types.validation_exploit_artifact


class PerFindingResult(TypedDict, closed=True):
    finding_id: "capo_continuum.types.finding_id.FindingId"
    """<p>The identifier of the finding.</p>"""
    exploitable: "capo_continuum.types.exploitability_verdict.ExploitabilityVerdict"
    """<p>The exploitable.</p>"""
    confidence: NotRequired[
        "capo_continuum.types.validation_confidence.ValidationConfidence"
    ]
    """<p>The confidence.</p>"""
    flow_verdicts: NotRequired["capo_continuum.types.flow_verdicts.FlowVerdicts"]
    """<p>The flow Verdicts.</p>"""
    reasoning_chain: NotRequired["capo_continuum.types.reasoning_steps.ReasoningSteps"]
    """<p>The reasoning Chain.</p>"""
    exploit_artifact: NotRequired[
        "capo_continuum.types.validation_exploit_artifact.ValidationExploitArtifact"
    ]
    """<p>A concrete exploit payload and the effect validation observed from it.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PerFindingResult:
    out: PerFindingResult = {}  # type: ignore[typeddict-item]
    if data.get("findingId") is not None:
        out["finding_id"] = data["findingId"]
    else:
        out["finding_id"] = ""
    if data.get("exploitable") is not None:
        import capo_continuum.types.exploitability_verdict

        out["exploitable"] = (
            capo_continuum.types.exploitability_verdict._deserialize_json(
                data["exploitable"]
            )
        )
    else:
        import typing

        out["exploitable"] = typing.cast(
            "capo_continuum.types.exploitability_verdict.ExploitabilityVerdict", ""
        )
    if data.get("confidence") is not None:
        out["confidence"] = float(data["confidence"])
    if data.get("flowVerdicts") is not None:
        import capo_continuum.types.flow_verdicts

        out["flow_verdicts"] = capo_continuum.types.flow_verdicts._deserialize_json(
            data["flowVerdicts"]
        )
    if data.get("reasoningChain") is not None:
        import capo_continuum.types.reasoning_steps

        out["reasoning_chain"] = capo_continuum.types.reasoning_steps._deserialize_json(
            data["reasoningChain"]
        )
    if data.get("exploitArtifact") is not None:
        import capo_continuum.types.validation_exploit_artifact

        out["exploit_artifact"] = (
            capo_continuum.types.validation_exploit_artifact._deserialize_json(
                data["exploitArtifact"]
            )
        )
    return out
