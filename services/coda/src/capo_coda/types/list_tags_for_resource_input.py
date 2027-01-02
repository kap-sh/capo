"""Generated from Smithy shape ``com.amazonaws.coda#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda.types.arn


class ListTagsForResourceInput(TypedDict, closed=True):
    resource_arn: "capo_coda.types.arn.Arn"
    """<p>The ARN of the resource whose tags to return.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    return out
