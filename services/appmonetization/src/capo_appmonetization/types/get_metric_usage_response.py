"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetMetricUsageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.metric_usage_list
    import capo_appmonetization.types.next_token


class GetMetricUsageResponse(TypedDict, closed=True):
    usage: "capo_appmonetization.types.metric_usage_list.MetricUsageList"
    """One entry per metric in this page, carrying its usage over the window. A metric with no events in the window is returned with usage = 0."""
    next_token: NotRequired["capo_appmonetization.types.next_token.NextToken"]
    """Opaque continuation token. Present when more metrics remain; pass it back (with the same window) to read the next page. Absent on the last page."""


# --- restJson1 ser/de ---
def serialize_json(value: GetMetricUsageResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.metric_usage_list

    out["usage"] = capo_appmonetization.types.metric_usage_list.serialize_json(
        value["usage"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> GetMetricUsageResponse:
    out: GetMetricUsageResponse = {}  # type: ignore[typeddict-item]
    if data.get("usage") is not None:
        import capo_appmonetization.types.metric_usage_list

        out["usage"] = capo_appmonetization.types.metric_usage_list.deserialize_json(
            data["usage"]
        )
    else:
        out["usage"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
