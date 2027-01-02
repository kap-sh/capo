"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.association_summaries
    import capo_sagemaker.types.next_token


class ListAssociationsResponse(TypedDict, closed=True):
    association_summaries: NotRequired[
        "capo_sagemaker.types.association_summaries.AssociationSummaries"
    ]
    """<p>A list of associations and their properties.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token for getting the next set of associations, if there are any.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAssociationsResponse:
    out: ListAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssociationSummaries") is not None:
        import capo_sagemaker.types.association_summaries

        out["association_summaries"] = (
            capo_sagemaker.types.association_summaries._deserialize_aws_json_1_1(
                data["AssociationSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
