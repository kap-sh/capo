"""Generated from Smithy shape ``com.amazonaws.wellarchitected#PillarReviewSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.notes
    import capo_wellarchitected.types.pillar_id
    import capo_wellarchitected.types.pillar_name
    import capo_wellarchitected.types.risk_counts


class PillarReviewSummary(TypedDict, closed=True):
    pillar_id: NotRequired["capo_wellarchitected.types.pillar_id.PillarId"]
    pillar_name: NotRequired["capo_wellarchitected.types.pillar_name.PillarName"]
    notes: NotRequired["capo_wellarchitected.types.notes.Notes"]
    risk_counts: NotRequired["capo_wellarchitected.types.risk_counts.RiskCounts"]
    prioritized_risk_counts: NotRequired[
        "capo_wellarchitected.types.risk_counts.RiskCounts"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PillarReviewSummary:
    out: PillarReviewSummary = {}  # type: ignore[typeddict-item]
    if data.get("PillarId") is not None:
        out["pillar_id"] = data["PillarId"]
    if data.get("PillarName") is not None:
        out["pillar_name"] = data["PillarName"]
    if data.get("Notes") is not None:
        out["notes"] = data["Notes"]
    if data.get("RiskCounts") is not None:
        import capo_wellarchitected.types.risk_counts

        out["risk_counts"] = capo_wellarchitected.types.risk_counts._deserialize_json(
            data["RiskCounts"]
        )
    if data.get("PrioritizedRiskCounts") is not None:
        import capo_wellarchitected.types.risk_counts

        out["prioritized_risk_counts"] = (
            capo_wellarchitected.types.risk_counts._deserialize_json(
                data["PrioritizedRiskCounts"]
            )
        )
    return out
