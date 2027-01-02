"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListFeatureGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.feature_group_summaries
    import capo_sagemaker.types.next_token


class ListFeatureGroupsResponse(TypedDict, closed=True):
    feature_group_summaries: NotRequired[
        "capo_sagemaker.types.feature_group_summaries.FeatureGroupSummaries"
    ]
    """<p>A summary of feature groups.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token to resume pagination of <code>ListFeatureGroups</code> results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListFeatureGroupsResponse:
    out: ListFeatureGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("FeatureGroupSummaries") is not None:
        import capo_sagemaker.types.feature_group_summaries

        out["feature_group_summaries"] = (
            capo_sagemaker.types.feature_group_summaries._deserialize_aws_json_1_1(
                data["FeatureGroupSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
