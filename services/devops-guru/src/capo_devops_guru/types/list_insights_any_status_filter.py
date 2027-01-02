"""Generated from Smithy shape ``com.amazonaws.devopsguru#ListInsightsAnyStatusFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.insight_type
    import capo_devops_guru.types.start_time_range


class ListInsightsAnyStatusFilter(TypedDict, closed=True):
    type: "capo_devops_guru.types.insight_type.InsightType"
    """<p> Use to filter for either <code>REACTIVE</code> or <code>PROACTIVE</code> insights. </p>"""
    start_time_range: "capo_devops_guru.types.start_time_range.StartTimeRange"
    """<p> A time range used to specify when the behavior of the filtered insights started. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListInsightsAnyStatusFilter) -> dict:
    out: dict = {}
    import capo_devops_guru.types.insight_type

    out["Type"] = capo_devops_guru.types.insight_type._serialize_json(value["type"])
    import capo_devops_guru.types.start_time_range

    out["StartTimeRange"] = capo_devops_guru.types.start_time_range._serialize_json(
        value["start_time_range"]
    )
    return out
