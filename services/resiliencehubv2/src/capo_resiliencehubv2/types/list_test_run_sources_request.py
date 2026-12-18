"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListTestRunSourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.max_results
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.test_run_id
    import capo_resiliencehubv2.types.test_run_source_type


class ListTestRunSourcesRequest(TypedDict, closed=True):
    test_run_id: "capo_resiliencehubv2.types.test_run_id.TestRunId"
    """<p>The identifier of the test run to list sources for.</p>"""
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    """<p>The ARN of the service the test run belongs to.</p>"""
    type: NotRequired[
        "capo_resiliencehubv2.types.test_run_source_type.TestRunSourceType"
    ]
    """<p>Filter sources by type.</p>"""
    max_results: NotRequired["capo_resiliencehubv2.types.max_results.MaxResults"]
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def serialize_json(value: ListTestRunSourcesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTestRunSourcesRequest:
    out: ListTestRunSourcesRequest = {}  # type: ignore[typeddict-item]
    if data.get("testRunId") is not None:
        out["test_run_id"] = data["testRunId"]
    else:
        out["test_run_id"] = ""
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    else:
        out["service_arn"] = ""
    if data.get("type") is not None:
        import capo_resiliencehubv2.types.test_run_source_type

        out["type"] = capo_resiliencehubv2.types.test_run_source_type.deserialize_json(
            data["type"]
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
