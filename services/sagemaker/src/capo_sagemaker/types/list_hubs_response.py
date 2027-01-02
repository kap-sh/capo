"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListHubsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.hub_info_list
    import capo_sagemaker.types.next_token


class ListHubsResponse(TypedDict, closed=True):
    hub_summaries: NotRequired["capo_sagemaker.types.hub_info_list.HubInfoList"]
    """<p>The summaries of the listed hubs.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker returns this token. To retrieve the next set of hubs, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListHubsResponse:
    out: ListHubsResponse = {}  # type: ignore[typeddict-item]
    if data.get("HubSummaries") is not None:
        import capo_sagemaker.types.hub_info_list

        out["hub_summaries"] = (
            capo_sagemaker.types.hub_info_list._deserialize_aws_json_1_1(
                data["HubSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
