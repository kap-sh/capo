"""Generated from Smithy shape ``com.amazonaws.rum#ListRumMetricsDestinationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rum.types.metric_destination_summary_list


class ListRumMetricsDestinationsResponse(TypedDict, closed=True):
    destinations: NotRequired[
        "capo_rum.types.metric_destination_summary_list.MetricDestinationSummaryList"
    ]
    """<p>The list of CloudWatch RUM extended metrics destinations associated with the app monitor that you specified.</p>"""
    next_token: NotRequired["str"]
    """<p>A token that you can use in a subsequent operation to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRumMetricsDestinationsResponse:
    out: ListRumMetricsDestinationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Destinations") is not None:
        import capo_rum.types.metric_destination_summary_list

        out["destinations"] = (
            capo_rum.types.metric_destination_summary_list._deserialize_json(
                data["Destinations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
