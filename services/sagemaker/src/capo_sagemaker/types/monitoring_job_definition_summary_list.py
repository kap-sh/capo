"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringJobDefinitionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_job_definition_summary

MonitoringJobDefinitionSummaryList: TypeAlias = list[
    "capo_sagemaker.types.monitoring_job_definition_summary.MonitoringJobDefinitionSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MonitoringJobDefinitionSummaryList:
    import capo_sagemaker.types.monitoring_job_definition_summary

    out: MonitoringJobDefinitionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.monitoring_job_definition_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
