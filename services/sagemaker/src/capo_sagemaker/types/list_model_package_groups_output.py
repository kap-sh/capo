"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListModelPackageGroupsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_package_group_summary_list
    import capo_sagemaker.types.next_token


class ListModelPackageGroupsOutput(TypedDict, closed=True):
    model_package_group_summary_list: NotRequired[
        "capo_sagemaker.types.model_package_group_summary_list.ModelPackageGroupSummaryList"
    ]
    """<p>A list of summaries of the model groups in your Amazon Web Services account.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker returns this token. To retrieve the next set of model groups, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListModelPackageGroupsOutput:
    out: ListModelPackageGroupsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ModelPackageGroupSummaryList") is not None:
        import capo_sagemaker.types.model_package_group_summary_list

        out["model_package_group_summary_list"] = (
            capo_sagemaker.types.model_package_group_summary_list._deserialize_aws_json_1_1(
                data["ModelPackageGroupSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
