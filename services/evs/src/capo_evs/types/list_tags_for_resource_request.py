"""Generated from Smithy shape ``com.amazonaws.evs#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_evs.types.arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_evs.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) that identifies the resource to list tags for.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    return out
