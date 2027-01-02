"""Generated from Smithy shape ``com.amazonaws.devopsguru#ListInsightsStatusFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.list_insights_any_status_filter
    import capo_devops_guru.types.list_insights_closed_status_filter
    import capo_devops_guru.types.list_insights_ongoing_status_filter


class ListInsightsStatusFilter(TypedDict, closed=True):
    ongoing: NotRequired[
        "capo_devops_guru.types.list_insights_ongoing_status_filter.ListInsightsOngoingStatusFilter"
    ]
    """<p> A <code>ListInsightsAnyStatusFilter</code> that specifies ongoing insights that are either <code>REACTIVE</code> or <code>PROACTIVE</code>. </p>"""
    closed: NotRequired[
        "capo_devops_guru.types.list_insights_closed_status_filter.ListInsightsClosedStatusFilter"
    ]
    """<p> A <code>ListInsightsClosedStatusFilter</code> that specifies closed insights that are either <code>REACTIVE</code> or <code>PROACTIVE</code>. </p>"""
    any: NotRequired[
        "capo_devops_guru.types.list_insights_any_status_filter.ListInsightsAnyStatusFilter"
    ]
    """<p> A <code>ListInsightsAnyStatusFilter</code> that specifies insights of any status that are either <code>REACTIVE</code> or <code>PROACTIVE</code>. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListInsightsStatusFilter) -> dict:
    out: dict = {}
    if "ongoing" in value:
        import capo_devops_guru.types.list_insights_ongoing_status_filter

        out["Ongoing"] = (
            capo_devops_guru.types.list_insights_ongoing_status_filter._serialize_json(
                value["ongoing"]
            )
        )
    if "closed" in value:
        import capo_devops_guru.types.list_insights_closed_status_filter

        out["Closed"] = (
            capo_devops_guru.types.list_insights_closed_status_filter._serialize_json(
                value["closed"]
            )
        )
    if "any" in value:
        import capo_devops_guru.types.list_insights_any_status_filter

        out["Any"] = (
            capo_devops_guru.types.list_insights_any_status_filter._serialize_json(
                value["any"]
            )
        )
    return out
