"""Generated from Smithy shape ``com.amazonaws.sagemaker#RetryPipelineExecutionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.idempotency_token
    import capo_sagemaker.types.parallelism_configuration
    import capo_sagemaker.types.pipeline_execution_arn


class RetryPipelineExecutionRequest(TypedDict, closed=True):
    pipeline_execution_arn: NotRequired[
        "capo_sagemaker.types.pipeline_execution_arn.PipelineExecutionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the pipeline execution.</p>"""
    client_request_token: NotRequired[
        "capo_sagemaker.types.idempotency_token.IdempotencyToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the operation. An idempotent operation completes no more than once.</p>"""
    parallelism_configuration: NotRequired[
        "capo_sagemaker.types.parallelism_configuration.ParallelismConfiguration"
    ]
    """<p>This configuration, if specified, overrides the parallelism configuration of the parent pipeline.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RetryPipelineExecutionRequest) -> dict:
    out: dict = {}
    if "pipeline_execution_arn" in value:
        out["PipelineExecutionArn"] = value["pipeline_execution_arn"]
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "parallelism_configuration" in value:
        import capo_sagemaker.types.parallelism_configuration

        out["ParallelismConfiguration"] = (
            capo_sagemaker.types.parallelism_configuration._serialize_aws_json_1_1(
                value["parallelism_configuration"]
            )
        )
    return out
