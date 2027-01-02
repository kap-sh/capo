"""Generated from Smithy shape ``com.amazonaws.forecast#ListMonitorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.monitors
    import capo_forecast.types.next_token


class ListMonitorsResponse(TypedDict, closed=True):
    monitors: NotRequired["capo_forecast.types.monitors.Monitors"]
    """<p>An array of objects that summarize each monitor's properties.</p>"""
    next_token: NotRequired["capo_forecast.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Forecast returns this token. To retrieve the next set of results, use the token in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListMonitorsResponse:
    out: ListMonitorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Monitors") is not None:
        import capo_forecast.types.monitors

        out["monitors"] = capo_forecast.types.monitors._deserialize_aws_json_1_1(
            data["Monitors"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
