"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListHumanTaskUisResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.human_task_ui_summaries
    import capo_sagemaker.types.next_token


class ListHumanTaskUisResponse(TypedDict, closed=True):
    human_task_ui_summaries: NotRequired[
        "capo_sagemaker.types.human_task_ui_summaries.HumanTaskUiSummaries"
    ]
    """<p>An array of objects describing the human task user interfaces.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token to resume pagination.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListHumanTaskUisResponse:
    out: ListHumanTaskUisResponse = {}  # type: ignore[typeddict-item]
    if data.get("HumanTaskUiSummaries") is not None:
        import capo_sagemaker.types.human_task_ui_summaries

        out["human_task_ui_summaries"] = (
            capo_sagemaker.types.human_task_ui_summaries._deserialize_aws_json_1_1(
                data["HumanTaskUiSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
