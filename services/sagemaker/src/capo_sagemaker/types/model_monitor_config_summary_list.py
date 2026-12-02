"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMonitorConfigSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_config_summary

ModelMonitorConfigSummaryList: TypeAlias = list[
    "capo_sagemaker.types.model_monitor_config_summary.ModelMonitorConfigSummary"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ModelMonitorConfigSummaryList) -> list:
    import capo_sagemaker.types.model_monitor_config_summary

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.model_monitor_config_summary.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> ModelMonitorConfigSummaryList:
    import capo_sagemaker.types.model_monitor_config_summary

    out: ModelMonitorConfigSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.model_monitor_config_summary.deserialize_aws_json_1_1(
                item
            )
        )
    return out
