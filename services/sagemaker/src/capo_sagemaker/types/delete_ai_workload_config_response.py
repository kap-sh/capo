"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeleteAIWorkloadConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_workload_config_arn


class DeleteAIWorkloadConfigResponse(TypedDict, closed=True):
    ai_workload_config_arn: NotRequired[
        "capo_sagemaker.types.ai_workload_config_arn.AIWorkloadConfigArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the deleted AI workload configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteAIWorkloadConfigResponse:
    out: DeleteAIWorkloadConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("AIWorkloadConfigArn") is not None:
        out["ai_workload_config_arn"] = data["AIWorkloadConfigArn"]
    return out
