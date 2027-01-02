"""Generated from Smithy shape ``com.amazonaws.continuum#FlowVerdict``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.artifact_citations
    import capo_continuum.types.attack_flow_id
    import capo_continuum.types.flow_verdict_value
    import capo_continuum.types.validation_confidence


class FlowVerdict(TypedDict, closed=True):
    flow_id: "capo_continuum.types.attack_flow_id.AttackFlowId"
    """<p>The identifier of the flow.</p>"""
    verdict: "capo_continuum.types.flow_verdict_value.FlowVerdictValue"
    """<p>The verdict.</p>"""
    confidence: NotRequired[
        "capo_continuum.types.validation_confidence.ValidationConfidence"
    ]
    """<p>The confidence.</p>"""
    evidence: NotRequired["capo_continuum.types.artifact_citations.ArtifactCitations"]
    """<p>The evidence.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FlowVerdict:
    out: FlowVerdict = {}  # type: ignore[typeddict-item]
    if data.get("flowId") is not None:
        out["flow_id"] = data["flowId"]
    else:
        out["flow_id"] = ""
    if data.get("verdict") is not None:
        import capo_continuum.types.flow_verdict_value

        out["verdict"] = capo_continuum.types.flow_verdict_value._deserialize_json(
            data["verdict"]
        )
    else:
        import typing

        out["verdict"] = typing.cast(
            "capo_continuum.types.flow_verdict_value.FlowVerdictValue", ""
        )
    if data.get("confidence") is not None:
        out["confidence"] = float(data["confidence"])
    if data.get("evidence") is not None:
        import capo_continuum.types.artifact_citations

        out["evidence"] = capo_continuum.types.artifact_citations._deserialize_json(
            data["evidence"]
        )
    return out
