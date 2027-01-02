"""Generated from Smithy shape ``com.amazonaws.sagemaker#DataQualityBaselineConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_constraints_resource
    import capo_sagemaker.types.monitoring_statistics_resource
    import capo_sagemaker.types.processing_job_name


class DataQualityBaselineConfig(TypedDict, closed=True):
    baselining_job_name: NotRequired[
        "capo_sagemaker.types.processing_job_name.ProcessingJobName"
    ]
    """<p>The name of the job that performs baselining for the data quality monitoring job.</p>"""
    constraints_resource: NotRequired[
        "capo_sagemaker.types.monitoring_constraints_resource.MonitoringConstraintsResource"
    ]
    statistics_resource: NotRequired[
        "capo_sagemaker.types.monitoring_statistics_resource.MonitoringStatisticsResource"
    ]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataQualityBaselineConfig) -> dict:
    out: dict = {}
    if "baselining_job_name" in value:
        out["BaseliningJobName"] = value["baselining_job_name"]
    if "constraints_resource" in value:
        import capo_sagemaker.types.monitoring_constraints_resource

        out["ConstraintsResource"] = (
            capo_sagemaker.types.monitoring_constraints_resource._serialize_aws_json_1_1(
                value["constraints_resource"]
            )
        )
    if "statistics_resource" in value:
        import capo_sagemaker.types.monitoring_statistics_resource

        out["StatisticsResource"] = (
            capo_sagemaker.types.monitoring_statistics_resource._serialize_aws_json_1_1(
                value["statistics_resource"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> DataQualityBaselineConfig:
    out: DataQualityBaselineConfig = {}  # type: ignore[typeddict-item]
    if data.get("BaseliningJobName") is not None:
        out["baselining_job_name"] = data["BaseliningJobName"]
    if data.get("ConstraintsResource") is not None:
        import capo_sagemaker.types.monitoring_constraints_resource

        out["constraints_resource"] = (
            capo_sagemaker.types.monitoring_constraints_resource._deserialize_aws_json_1_1(
                data["ConstraintsResource"]
            )
        )
    if data.get("StatisticsResource") is not None:
        import capo_sagemaker.types.monitoring_statistics_resource

        out["statistics_resource"] = (
            capo_sagemaker.types.monitoring_statistics_resource._deserialize_aws_json_1_1(
                data["StatisticsResource"]
            )
        )
    return out
