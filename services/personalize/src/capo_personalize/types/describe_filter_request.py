"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeFilterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn


class DescribeFilterRequest(TypedDict, closed=True):
    filter_arn: "capo_personalize.types.arn.Arn"
    """<p>The ARN of the filter to describe.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeFilterRequest) -> dict:
    out: dict = {}
    out["filterArn"] = value["filter_arn"]
    return out
