"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListMlflowTrackingServersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.tracking_server_summary_list


class ListMlflowTrackingServersResponse(TypedDict, closed=True):
    tracking_server_summaries: NotRequired[
        "capo_sagemaker.types.tracking_server_summary_list.TrackingServerSummaryList"
    ]
    """<p>A list of tracking servers according to chosen filters.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListMlflowTrackingServersResponse:
    out: ListMlflowTrackingServersResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrackingServerSummaries") is not None:
        import capo_sagemaker.types.tracking_server_summary_list

        out["tracking_server_summaries"] = (
            capo_sagemaker.types.tracking_server_summary_list._deserialize_aws_json_1_1(
                data["TrackingServerSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
