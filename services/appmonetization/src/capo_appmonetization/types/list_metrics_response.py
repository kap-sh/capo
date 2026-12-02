"""Generated from Smithy shape ``com.amazonaws.appmonetization#ListMetricsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.metric_list
    import capo_appmonetization.types.next_token


class ListMetricsResponse(TypedDict, closed=True):
    metrics: "capo_appmonetization.types.metric_list.MetricList"
    """A list of metrics."""
    next_token: NotRequired["capo_appmonetization.types.next_token.NextToken"]
    """An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListMetricsResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.metric_list

    out["metrics"] = capo_appmonetization.types.metric_list.serialize_json(
        value["metrics"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListMetricsResponse:
    out: ListMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("metrics") is not None:
        import capo_appmonetization.types.metric_list

        out["metrics"] = capo_appmonetization.types.metric_list.deserialize_json(
            data["metrics"]
        )
    else:
        out["metrics"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
