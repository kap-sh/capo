"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateCompilationJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.compilation_job_arn


class CreateCompilationJobResponse(TypedDict, closed=True):
    compilation_job_arn: NotRequired[
        "capo_sagemaker.types.compilation_job_arn.CompilationJobArn"
    ]
    """<p>If the action is successful, the service sends back an HTTP 200 response. Amazon SageMaker AI returns the following data in JSON format:</p> <ul> <li> <p> <code>CompilationJobArn</code>: The Amazon Resource Name (ARN) of the compiled job.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateCompilationJobResponse:
    out: CreateCompilationJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("CompilationJobArn") is not None:
        out["compilation_job_arn"] = data["CompilationJobArn"]
    return out
