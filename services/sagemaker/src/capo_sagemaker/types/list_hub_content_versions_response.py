"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListHubContentVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.hub_content_info_list
    import capo_sagemaker.types.next_token


class ListHubContentVersionsResponse(TypedDict, closed=True):
    hub_content_summaries: NotRequired[
        "capo_sagemaker.types.hub_content_info_list.HubContentInfoList"
    ]
    """<p>The summaries of the listed hub content versions.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker returns this token. To retrieve the next set of hub content versions, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListHubContentVersionsResponse:
    out: ListHubContentVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("HubContentSummaries") is not None:
        import capo_sagemaker.types.hub_content_info_list

        out["hub_content_summaries"] = (
            capo_sagemaker.types.hub_content_info_list._deserialize_aws_json_1_1(
                data["HubContentSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
