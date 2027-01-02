"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateAIWorkloadConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_dataset_config
    import capo_sagemaker.types.ai_entity_name
    import capo_sagemaker.types.ai_workload_configs
    import capo_sagemaker.types.tag_list


class CreateAIWorkloadConfigRequest(TypedDict, closed=True):
    ai_workload_config_name: NotRequired[
        "capo_sagemaker.types.ai_entity_name.AIEntityName"
    ]
    """<p>The name of the AI workload configuration. The name must be unique within your Amazon Web Services account in the current Amazon Web Services Region.</p>"""
    dataset_config: NotRequired[
        "capo_sagemaker.types.ai_dataset_config.AIDatasetConfig"
    ]
    """<p>The dataset configuration for the workload. Specify input data channels with their data sources for benchmark workloads.</p>"""
    ai_workload_configs: NotRequired[
        "capo_sagemaker.types.ai_workload_configs.AIWorkloadConfigs"
    ]
    """<p>The benchmark tool configuration and workload specification. Provide the specification as an inline YAML or JSON string.</p>"""
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p>The metadata that you apply to Amazon Web Services resources to help you categorize and organize them. Each tag consists of a key and a value, both of which you define. For more information, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html">Tagging Amazon Web Services Resources</a> in the Amazon Web Services General Reference.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateAIWorkloadConfigRequest) -> dict:
    out: dict = {}
    if "ai_workload_config_name" in value:
        out["AIWorkloadConfigName"] = value["ai_workload_config_name"]
    if "dataset_config" in value:
        import capo_sagemaker.types.ai_dataset_config

        out["DatasetConfig"] = (
            capo_sagemaker.types.ai_dataset_config._serialize_aws_json_1_1(
                value["dataset_config"]
            )
        )
    if "ai_workload_configs" in value:
        import capo_sagemaker.types.ai_workload_configs

        out["AIWorkloadConfigs"] = (
            capo_sagemaker.types.ai_workload_configs._serialize_aws_json_1_1(
                value["ai_workload_configs"]
            )
        )
    if "tags" in value:
        import capo_sagemaker.types.tag_list

        out["Tags"] = capo_sagemaker.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out
