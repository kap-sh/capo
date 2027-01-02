"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateWorkforceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.workforce_arn


class CreateWorkforceResponse(TypedDict, closed=True):
    workforce_arn: NotRequired["capo_sagemaker.types.workforce_arn.WorkforceArn"]
    """<p>The Amazon Resource Name (ARN) of the workforce.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateWorkforceResponse:
    out: CreateWorkforceResponse = {}  # type: ignore[typeddict-item]
    if data.get("WorkforceArn") is not None:
        out["workforce_arn"] = data["WorkforceArn"]
    return out
