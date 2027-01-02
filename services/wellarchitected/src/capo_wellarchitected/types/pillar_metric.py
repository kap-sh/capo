"""Generated from Smithy shape ``com.amazonaws.wellarchitected#PillarMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.pillar_id
    import capo_wellarchitected.types.question_metrics
    import capo_wellarchitected.types.risk_counts


class PillarMetric(TypedDict, closed=True):
    pillar_id: NotRequired["capo_wellarchitected.types.pillar_id.PillarId"]
    risk_counts: NotRequired["capo_wellarchitected.types.risk_counts.RiskCounts"]
    questions: NotRequired[
        "capo_wellarchitected.types.question_metrics.QuestionMetrics"
    ]
    """<p>The questions that have been identified as risks in the pillar.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PillarMetric:
    out: PillarMetric = {}  # type: ignore[typeddict-item]
    if data.get("PillarId") is not None:
        out["pillar_id"] = data["PillarId"]
    if data.get("RiskCounts") is not None:
        import capo_wellarchitected.types.risk_counts

        out["risk_counts"] = capo_wellarchitected.types.risk_counts._deserialize_json(
            data["RiskCounts"]
        )
    if data.get("Questions") is not None:
        import capo_wellarchitected.types.question_metrics

        out["questions"] = (
            capo_wellarchitected.types.question_metrics._deserialize_json(
                data["Questions"]
            )
        )
    return out
