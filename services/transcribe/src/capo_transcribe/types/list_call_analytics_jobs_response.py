"""Generated from Smithy shape ``com.amazonaws.transcribe#ListCallAnalyticsJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.call_analytics_job_status
    import capo_transcribe.types.call_analytics_job_summaries
    import capo_transcribe.types.next_token


class ListCallAnalyticsJobsResponse(TypedDict, closed=True):
    status: NotRequired[
        "capo_transcribe.types.call_analytics_job_status.CallAnalyticsJobStatus"
    ]
    """<p>Lists all Call Analytics jobs that have the status specified in your request. Jobs are ordered by creation date, with the newest job first.</p>"""
    next_token: NotRequired["capo_transcribe.types.next_token.NextToken"]
    """<p>If <code>NextToken</code> is present in your response, it indicates that not all results are displayed. To view the next set of results, copy the string associated with the <code>NextToken</code> parameter in your results output, then run your request again including <code>NextToken</code> with the value of the copied string. Repeat as needed to view all your results.</p>"""
    call_analytics_job_summaries: NotRequired[
        "capo_transcribe.types.call_analytics_job_summaries.CallAnalyticsJobSummaries"
    ]
    """<p>Provides a summary of information about each result.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCallAnalyticsJobsResponse:
    out: ListCallAnalyticsJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_transcribe.types.call_analytics_job_status

        out["status"] = (
            capo_transcribe.types.call_analytics_job_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("CallAnalyticsJobSummaries") is not None:
        import capo_transcribe.types.call_analytics_job_summaries

        out["call_analytics_job_summaries"] = (
            capo_transcribe.types.call_analytics_job_summaries._deserialize_aws_json_1_1(
                data["CallAnalyticsJobSummaries"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListCallAnalyticsJobsResponse:
    out: ListCallAnalyticsJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_transcribe.types.call_analytics_job_status

        out["status"] = (
            capo_transcribe.types.call_analytics_job_status._deserialize_cbor(
                data["Status"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("CallAnalyticsJobSummaries") is not None:
        import capo_transcribe.types.call_analytics_job_summaries

        out["call_analytics_job_summaries"] = (
            capo_transcribe.types.call_analytics_job_summaries._deserialize_cbor(
                data["CallAnalyticsJobSummaries"]
            )
        )
    return out
