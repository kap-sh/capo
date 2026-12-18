"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListTestRunEventsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.max_results
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.test_run_id


class ListTestRunEventsRequest(TypedDict, closed=True):
    test_run_id: "capo_resiliencehubv2.types.test_run_id.TestRunId"
    """<p>The identifier of the test run to list events for.</p>"""
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    """<p>The ARN of the service the test run belongs to.</p>"""
    started_at: NotRequired["datetime.datetime"]
    """<p>Return events at or after this timestamp.</p>"""
    ended_at: NotRequired["datetime.datetime"]
    """<p>Return events at or before this timestamp.</p>"""
    max_results: NotRequired["capo_resiliencehubv2.types.max_results.MaxResults"]
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def serialize_json(value: ListTestRunEventsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTestRunEventsRequest:
    out: ListTestRunEventsRequest = {}  # type: ignore[typeddict-item]
    if data.get("testRunId") is not None:
        out["test_run_id"] = data["testRunId"]
    else:
        out["test_run_id"] = ""
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    else:
        out["service_arn"] = ""
    if data.get("startedAt") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["started_at"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["startedAt"]
            )
        )
    if data.get("endedAt") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["ended_at"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["endedAt"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
