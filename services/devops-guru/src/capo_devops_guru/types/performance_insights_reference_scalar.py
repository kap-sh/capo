"""Generated from Smithy shape ``com.amazonaws.devopsguru#PerformanceInsightsReferenceScalar``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.performance_insights_value_double


class PerformanceInsightsReferenceScalar(TypedDict, closed=True):
    value: NotRequired[
        "capo_devops_guru.types.performance_insights_value_double.PerformanceInsightsValueDouble"
    ]
    """<p>The reference value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PerformanceInsightsReferenceScalar:
    out: PerformanceInsightsReferenceScalar = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = float(data["Value"])
    return out
