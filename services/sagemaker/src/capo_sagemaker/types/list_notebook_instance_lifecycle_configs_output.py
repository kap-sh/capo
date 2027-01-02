"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListNotebookInstanceLifecycleConfigsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.notebook_instance_lifecycle_config_summary_list


class ListNotebookInstanceLifecycleConfigsOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker AI returns this token. To get the next set of lifecycle configurations, use it in the next request. </p>"""
    notebook_instance_lifecycle_configs: NotRequired[
        "capo_sagemaker.types.notebook_instance_lifecycle_config_summary_list.NotebookInstanceLifecycleConfigSummaryList"
    ]
    """<p>An array of <code>NotebookInstanceLifecycleConfiguration</code> objects, each listing a lifecycle configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListNotebookInstanceLifecycleConfigsOutput:
    out: ListNotebookInstanceLifecycleConfigsOutput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("NotebookInstanceLifecycleConfigs") is not None:
        import capo_sagemaker.types.notebook_instance_lifecycle_config_summary_list

        out["notebook_instance_lifecycle_configs"] = (
            capo_sagemaker.types.notebook_instance_lifecycle_config_summary_list._deserialize_aws_json_1_1(
                data["NotebookInstanceLifecycleConfigs"]
            )
        )
    return out
