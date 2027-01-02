"""Generated from Smithy shape ``com.amazonaws.sfn#DeleteActivityInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sfn.types.arn


class DeleteActivityInput(TypedDict, closed=True):
    activity_arn: "capo_sfn.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the activity to delete.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteActivityInput) -> dict:
    out: dict = {}
    out["activityArn"] = value["activity_arn"]
    return out
