"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeNotebookInstanceLifecycleConfigOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.last_modified_time
    import capo_sagemaker.types.notebook_instance_lifecycle_config_arn
    import capo_sagemaker.types.notebook_instance_lifecycle_config_list
    import capo_sagemaker.types.notebook_instance_lifecycle_config_name


class DescribeNotebookInstanceLifecycleConfigOutput(TypedDict, closed=True):
    notebook_instance_lifecycle_config_arn: NotRequired[
        "capo_sagemaker.types.notebook_instance_lifecycle_config_arn.NotebookInstanceLifecycleConfigArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the lifecycle configuration.</p>"""
    notebook_instance_lifecycle_config_name: NotRequired[
        "capo_sagemaker.types.notebook_instance_lifecycle_config_name.NotebookInstanceLifecycleConfigName"
    ]
    """<p>The name of the lifecycle configuration.</p>"""
    on_create: NotRequired[
        "capo_sagemaker.types.notebook_instance_lifecycle_config_list.NotebookInstanceLifecycleConfigList"
    ]
    """<p>The shell script that runs only once, when you create a notebook instance.</p>"""
    on_start: NotRequired[
        "capo_sagemaker.types.notebook_instance_lifecycle_config_list.NotebookInstanceLifecycleConfigList"
    ]
    """<p>The shell script that runs every time you start a notebook instance, including when you create the notebook instance.</p>"""
    last_modified_time: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>A timestamp that tells when the lifecycle configuration was last modified.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>A timestamp that tells when the lifecycle configuration was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeNotebookInstanceLifecycleConfigOutput:
    out: DescribeNotebookInstanceLifecycleConfigOutput = {}  # type: ignore[typeddict-item]
    if data.get("NotebookInstanceLifecycleConfigArn") is not None:
        out["notebook_instance_lifecycle_config_arn"] = data[
            "NotebookInstanceLifecycleConfigArn"
        ]
    if data.get("NotebookInstanceLifecycleConfigName") is not None:
        out["notebook_instance_lifecycle_config_name"] = data[
            "NotebookInstanceLifecycleConfigName"
        ]
    if data.get("OnCreate") is not None:
        import capo_sagemaker.types.notebook_instance_lifecycle_config_list

        out["on_create"] = (
            capo_sagemaker.types.notebook_instance_lifecycle_config_list._deserialize_aws_json_1_1(
                data["OnCreate"]
            )
        )
    if data.get("OnStart") is not None:
        import capo_sagemaker.types.notebook_instance_lifecycle_config_list

        out["on_start"] = (
            capo_sagemaker.types.notebook_instance_lifecycle_config_list._deserialize_aws_json_1_1(
                data["OnStart"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.last_modified_time

        out["last_modified_time"] = (
            capo_sagemaker.types.last_modified_time._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.creation_time

        out["creation_time"] = (
            capo_sagemaker.types.creation_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    return out
