"""Generated from Smithy shape ``com.amazonaws.rum#ListAppMonitorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rum.types.app_monitor_summary_list


class ListAppMonitorsResponse(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>A token that you can use in a subsequent operation to retrieve the next set of results.</p>"""
    app_monitor_summaries: NotRequired[
        "capo_rum.types.app_monitor_summary_list.AppMonitorSummaryList"
    ]
    """<p>An array of structures that contain information about the returned app monitors.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAppMonitorsResponse:
    out: ListAppMonitorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("AppMonitorSummaries") is not None:
        import capo_rum.types.app_monitor_summary_list

        out["app_monitor_summaries"] = (
            capo_rum.types.app_monitor_summary_list._deserialize_json(
                data["AppMonitorSummaries"]
            )
        )
    return out
