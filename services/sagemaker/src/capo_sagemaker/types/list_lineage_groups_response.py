"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListLineageGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.lineage_group_summaries
    import capo_sagemaker.types.next_token


class ListLineageGroupsResponse(TypedDict, closed=True):
    lineage_group_summaries: NotRequired[
        "capo_sagemaker.types.lineage_group_summaries.LineageGroupSummaries"
    ]
    """<p>A list of lineage groups and their properties.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker returns this token. To retrieve the next set of algorithms, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListLineageGroupsResponse:
    out: ListLineageGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LineageGroupSummaries") is not None:
        import capo_sagemaker.types.lineage_group_summaries

        out["lineage_group_summaries"] = (
            capo_sagemaker.types.lineage_group_summaries._deserialize_aws_json_1_1(
                data["LineageGroupSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
