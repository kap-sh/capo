"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListClusterEventsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_event_summaries
    import capo_sagemaker.types.next_token


class ListClusterEventsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token to retrieve the next set of results. Include this token in subsequent <code>ListClusterEvents</code> calls to fetch more events.</p>"""
    events: NotRequired[
        "capo_sagemaker.types.cluster_event_summaries.ClusterEventSummaries"
    ]
    """<p>A list of event summaries matching the specified criteria.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListClusterEventsResponse:
    out: ListClusterEventsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Events") is not None:
        import capo_sagemaker.types.cluster_event_summaries

        out["events"] = (
            capo_sagemaker.types.cluster_event_summaries._deserialize_aws_json_1_1(
                data["Events"]
            )
        )
    return out
