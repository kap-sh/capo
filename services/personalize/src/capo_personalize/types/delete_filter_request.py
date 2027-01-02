"""Generated from Smithy shape ``com.amazonaws.personalize#DeleteFilterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn


class DeleteFilterRequest(TypedDict, closed=True):
    filter_arn: "capo_personalize.types.arn.Arn"
    """<p>The ARN of the filter to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteFilterRequest) -> dict:
    out: dict = {}
    out["filterArn"] = value["filter_arn"]
    return out
