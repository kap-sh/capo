"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateCodeRepositoryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.code_repository_arn


class UpdateCodeRepositoryOutput(TypedDict, closed=True):
    code_repository_arn: NotRequired[
        "capo_sagemaker.types.code_repository_arn.CodeRepositoryArn"
    ]
    """<p>The ARN of the Git repository.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateCodeRepositoryOutput:
    out: UpdateCodeRepositoryOutput = {}  # type: ignore[typeddict-item]
    if data.get("CodeRepositoryArn") is not None:
        out["code_repository_arn"] = data["CodeRepositoryArn"]
    return out
