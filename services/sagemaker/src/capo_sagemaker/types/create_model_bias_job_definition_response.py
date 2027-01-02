"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateModelBiasJobDefinitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_job_definition_arn


class CreateModelBiasJobDefinitionResponse(TypedDict, closed=True):
    job_definition_arn: NotRequired[
        "capo_sagemaker.types.monitoring_job_definition_arn.MonitoringJobDefinitionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the model bias job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateModelBiasJobDefinitionResponse:
    out: CreateModelBiasJobDefinitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobDefinitionArn") is not None:
        out["job_definition_arn"] = data["JobDefinitionArn"]
    return out
