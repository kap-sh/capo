"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeAIWorkloadConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_dataset_config
    import capo_sagemaker.types.ai_entity_name
    import capo_sagemaker.types.ai_workload_config_arn
    import capo_sagemaker.types.ai_workload_configs
    import capo_sagemaker.types.tag_list
    import capo_sagemaker.types.timestamp


class DescribeAIWorkloadConfigResponse(TypedDict, closed=True):
    ai_workload_config_name: NotRequired[
        "capo_sagemaker.types.ai_entity_name.AIEntityName"
    ]
    """<p>The name of the AI workload configuration.</p>"""
    ai_workload_config_arn: NotRequired[
        "capo_sagemaker.types.ai_workload_config_arn.AIWorkloadConfigArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the AI workload configuration.</p>"""
    dataset_config: NotRequired[
        "capo_sagemaker.types.ai_dataset_config.AIDatasetConfig"
    ]
    """<p>The dataset configuration for the workload.</p>"""
    ai_workload_configs: NotRequired[
        "capo_sagemaker.types.ai_workload_configs.AIWorkloadConfigs"
    ]
    """<p>The benchmark tool configuration and workload specification.</p>"""
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p>The tags associated with the AI workload configuration.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that indicates when the AI workload configuration was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAIWorkloadConfigResponse:
    out: DescribeAIWorkloadConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("AIWorkloadConfigName") is not None:
        out["ai_workload_config_name"] = data["AIWorkloadConfigName"]
    if data.get("AIWorkloadConfigArn") is not None:
        out["ai_workload_config_arn"] = data["AIWorkloadConfigArn"]
    if data.get("DatasetConfig") is not None:
        import capo_sagemaker.types.ai_dataset_config

        out["dataset_config"] = (
            capo_sagemaker.types.ai_dataset_config._deserialize_aws_json_1_1(
                data["DatasetConfig"]
            )
        )
    if data.get("AIWorkloadConfigs") is not None:
        import capo_sagemaker.types.ai_workload_configs

        out["ai_workload_configs"] = (
            capo_sagemaker.types.ai_workload_configs._deserialize_aws_json_1_1(
                data["AIWorkloadConfigs"]
            )
        )
    if data.get("Tags") is not None:
        import capo_sagemaker.types.tag_list

        out["tags"] = capo_sagemaker.types.tag_list._deserialize_aws_json_1_1(
            data["Tags"]
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    return out
