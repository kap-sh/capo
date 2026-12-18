"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListServiceScoreEventsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.max_results
    import capo_resiliencehubv2.types.next_token


class ListServiceScoreEventsRequest(TypedDict, closed=True):
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    """<p>The ARN of the service to list score events for.</p>"""
    start_time: NotRequired["datetime.datetime"]
    """<p>The start time for filtering events.</p>"""
    end_time: NotRequired["datetime.datetime"]
    """<p>The end time for filtering events.</p>"""
    max_results: NotRequired["capo_resiliencehubv2.types.max_results.MaxResults"]
    """<p>The maximum number of events to return, from 1 to 100. The default is 100.</p>"""
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListServiceScoreEventsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListServiceScoreEventsRequest:
    out: ListServiceScoreEventsRequest = {}  # type: ignore[typeddict-item]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    else:
        out["service_arn"] = ""
    if data.get("startTime") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["start_time"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["startTime"]
            )
        )
    if data.get("endTime") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["end_time"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["endTime"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
