"""Generated from Smithy shape ``com.amazonaws.lambda#DeadLetterConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.resource_arn


class DeadLetterConfig(TypedDict, closed=True):
    target_arn: NotRequired["capo_lambda.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of an Amazon SQS queue or Amazon SNS topic.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeadLetterConfig) -> dict:
    out: dict = {}
    if "target_arn" in value:
        out["TargetArn"] = value["target_arn"]
    return out


def _deserialize_json(data: dict) -> DeadLetterConfig:
    out: DeadLetterConfig = {}  # type: ignore[typeddict-item]
    if data.get("TargetArn") is not None:
        out["target_arn"] = data["TargetArn"]
    return out
