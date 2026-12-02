"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMonitorExecutionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_execution_summary

ModelMonitorExecutionSummaryList: TypeAlias = list[
    "capo_sagemaker.types.model_monitor_execution_summary.ModelMonitorExecutionSummary"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ModelMonitorExecutionSummaryList) -> list:
    import capo_sagemaker.types.model_monitor_execution_summary

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.model_monitor_execution_summary.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> ModelMonitorExecutionSummaryList:
    import capo_sagemaker.types.model_monitor_execution_summary

    out: ModelMonitorExecutionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.model_monitor_execution_summary.deserialize_aws_json_1_1(
                item
            )
        )
    return out
