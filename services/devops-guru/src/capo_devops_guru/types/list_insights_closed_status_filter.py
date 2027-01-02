"""Generated from Smithy shape ``com.amazonaws.devopsguru#ListInsightsClosedStatusFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.end_time_range
    import capo_devops_guru.types.insight_type


class ListInsightsClosedStatusFilter(TypedDict, closed=True):
    type: "capo_devops_guru.types.insight_type.InsightType"
    """<p> Use to filter for either <code>REACTIVE</code> or <code>PROACTIVE</code> insights. </p>"""
    end_time_range: "capo_devops_guru.types.end_time_range.EndTimeRange"
    """<p> A time range used to specify when the behavior of the filtered insights ended. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListInsightsClosedStatusFilter) -> dict:
    out: dict = {}
    import capo_devops_guru.types.insight_type

    out["Type"] = capo_devops_guru.types.insight_type._serialize_json(value["type"])
    import capo_devops_guru.types.end_time_range

    out["EndTimeRange"] = capo_devops_guru.types.end_time_range._serialize_json(
        value["end_time_range"]
    )
    return out
