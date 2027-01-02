"""Generated from Smithy shape ``com.amazonaws.devopsguru#InsightHealth``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.mean_time_to_recover_in_milliseconds
    import capo_devops_guru.types.num_open_proactive_insights
    import capo_devops_guru.types.num_open_reactive_insights


class InsightHealth(TypedDict, closed=True):
    open_proactive_insights: (
        "capo_devops_guru.types.num_open_proactive_insights.NumOpenProactiveInsights"
    )
    """<p> The number of open proactive insights. </p>"""
    open_reactive_insights: (
        "capo_devops_guru.types.num_open_reactive_insights.NumOpenReactiveInsights"
    )
    """<p> The number of open reactive insights. </p>"""
    mean_time_to_recover_in_milliseconds: NotRequired[
        "capo_devops_guru.types.mean_time_to_recover_in_milliseconds.MeanTimeToRecoverInMilliseconds"
    ]
    """<p> The Meant Time to Recover (MTTR) for the insight. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InsightHealth:
    out: InsightHealth = {}  # type: ignore[typeddict-item]
    if data.get("OpenProactiveInsights") is not None:
        out["open_proactive_insights"] = data["OpenProactiveInsights"]
    else:
        out["open_proactive_insights"] = 0
    if data.get("OpenReactiveInsights") is not None:
        out["open_reactive_insights"] = data["OpenReactiveInsights"]
    else:
        out["open_reactive_insights"] = 0
    if data.get("MeanTimeToRecoverInMilliseconds") is not None:
        out["mean_time_to_recover_in_milliseconds"] = data[
            "MeanTimeToRecoverInMilliseconds"
        ]
    return out
