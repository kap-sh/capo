"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListModelCardVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_card_version_summary_list
    import capo_sagemaker.types.next_token


class ListModelCardVersionsResponse(TypedDict, closed=True):
    model_card_version_summary_list: NotRequired[
        "capo_sagemaker.types.model_card_version_summary_list.ModelCardVersionSummaryList"
    ]
    """<p>The summaries of the listed versions of the model card.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker returns this token. To retrieve the next set of model card versions, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListModelCardVersionsResponse:
    out: ListModelCardVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelCardVersionSummaryList") is not None:
        import capo_sagemaker.types.model_card_version_summary_list

        out["model_card_version_summary_list"] = (
            capo_sagemaker.types.model_card_version_summary_list._deserialize_aws_json_1_1(
                data["ModelCardVersionSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
