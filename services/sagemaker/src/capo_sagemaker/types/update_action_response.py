"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateActionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.action_arn


class UpdateActionResponse(TypedDict, closed=True):
    action_arn: NotRequired["capo_sagemaker.types.action_arn.ActionArn"]
    """<p>The Amazon Resource Name (ARN) of the action.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateActionResponse:
    out: UpdateActionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ActionArn") is not None:
        out["action_arn"] = data["ActionArn"]
    return out
