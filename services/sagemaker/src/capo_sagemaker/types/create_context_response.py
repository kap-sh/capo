"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateContextResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.context_arn


class CreateContextResponse(TypedDict, closed=True):
    context_arn: NotRequired["capo_sagemaker.types.context_arn.ContextArn"]
    """<p>The Amazon Resource Name (ARN) of the context.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateContextResponse:
    out: CreateContextResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContextArn") is not None:
        out["context_arn"] = data["ContextArn"]
    return out
