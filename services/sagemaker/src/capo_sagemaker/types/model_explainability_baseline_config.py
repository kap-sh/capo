"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelExplainabilityBaselineConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_constraints_resource
    import capo_sagemaker.types.processing_job_name


class ModelExplainabilityBaselineConfig(TypedDict, closed=True):
    baselining_job_name: NotRequired[
        "capo_sagemaker.types.processing_job_name.ProcessingJobName"
    ]
    """<p>The name of the baseline model explainability job.</p>"""
    constraints_resource: NotRequired[
        "capo_sagemaker.types.monitoring_constraints_resource.MonitoringConstraintsResource"
    ]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelExplainabilityBaselineConfig) -> dict:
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
    return out


def _deserialize_aws_json_1_1(data: dict) -> ModelExplainabilityBaselineConfig:
    out: ModelExplainabilityBaselineConfig = {}  # type: ignore[typeddict-item]
    if data.get("BaseliningJobName") is not None:
        out["baselining_job_name"] = data["BaseliningJobName"]
    if data.get("ConstraintsResource") is not None:
        import capo_sagemaker.types.monitoring_constraints_resource

        out["constraints_resource"] = (
            capo_sagemaker.types.monitoring_constraints_resource._deserialize_aws_json_1_1(
                data["ConstraintsResource"]
            )
        )
    return out
