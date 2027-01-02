"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListNotebookInstancesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.notebook_instance_summary_list


class ListNotebookInstancesOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response to the previous <code>ListNotebookInstances</code> request was truncated, SageMaker AI returns this token. To retrieve the next set of notebook instances, use the token in the next request.</p>"""
    notebook_instances: NotRequired[
        "capo_sagemaker.types.notebook_instance_summary_list.NotebookInstanceSummaryList"
    ]
    """<p>An array of <code>NotebookInstanceSummary</code> objects, one for each notebook instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListNotebookInstancesOutput:
    out: ListNotebookInstancesOutput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("NotebookInstances") is not None:
        import capo_sagemaker.types.notebook_instance_summary_list

        out["notebook_instances"] = (
            capo_sagemaker.types.notebook_instance_summary_list._deserialize_aws_json_1_1(
                data["NotebookInstances"]
            )
        )
    return out
