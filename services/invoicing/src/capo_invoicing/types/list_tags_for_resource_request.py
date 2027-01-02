"""Generated from Smithy shape ``com.amazonaws.invoicing#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.tagris_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_invoicing.types.tagris_arn.TagrisArn"
    """<p>The Amazon Resource Name (ARN) of tags to list. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    return out
