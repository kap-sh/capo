"""Generated from Smithy shape ``com.amazonaws.wellarchitected#LensMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_arn
    import capo_wellarchitected.types.pillar_metrics
    import capo_wellarchitected.types.risk_counts


class LensMetric(TypedDict, closed=True):
    lens_arn: NotRequired["capo_wellarchitected.types.lens_arn.LensArn"]
    """<p>The lens ARN.</p>"""
    pillars: NotRequired["capo_wellarchitected.types.pillar_metrics.PillarMetrics"]
    """<p>The metrics for the pillars in a lens.</p>"""
    risk_counts: NotRequired["capo_wellarchitected.types.risk_counts.RiskCounts"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LensMetric:
    out: LensMetric = {}  # type: ignore[typeddict-item]
    if data.get("LensArn") is not None:
        out["lens_arn"] = data["LensArn"]
    if data.get("Pillars") is not None:
        import capo_wellarchitected.types.pillar_metrics

        out["pillars"] = capo_wellarchitected.types.pillar_metrics._deserialize_json(
            data["Pillars"]
        )
    if data.get("RiskCounts") is not None:
        import capo_wellarchitected.types.risk_counts

        out["risk_counts"] = capo_wellarchitected.types.risk_counts._deserialize_json(
            data["RiskCounts"]
        )
    return out
