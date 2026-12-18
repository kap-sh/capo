"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListReportsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.max_results
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.report_type
    import capo_resiliencehubv2.types.test_run_id


class ListReportsRequest(TypedDict, closed=True):
    service_arn: NotRequired["capo_resiliencehubv2.types.arn.Arn"]
    """<p>Optional. If not provided, lists all reports owned by the account.</p>"""
    report_type: NotRequired["capo_resiliencehubv2.types.report_type.ReportType"]
    """<p>Filter reports by type.</p>"""
    test_run_id: NotRequired["capo_resiliencehubv2.types.test_run_id.TestRunId"]
    max_results: NotRequired["capo_resiliencehubv2.types.max_results.MaxResults"]
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def serialize_json(value: ListReportsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListReportsRequest:
    out: ListReportsRequest = {}  # type: ignore[typeddict-item]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    if data.get("reportType") is not None:
        import capo_resiliencehubv2.types.report_type

        out["report_type"] = capo_resiliencehubv2.types.report_type.deserialize_json(
            data["reportType"]
        )
    if data.get("testRunId") is not None:
        out["test_run_id"] = data["testRunId"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
