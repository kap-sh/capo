"""Generated from Smithy shape ``com.amazonaws.odb#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_odb.types.request_tag_map
    import capo_odb.types.resource_arn


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_odb.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource to apply tags to.</p>"""
    tags: "capo_odb.types.request_tag_map.RequestTagMap"
    """<p>The list of tags to apply to the resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_odb.types.request_tag_map

    out["tags"] = capo_odb.types.request_tag_map._serialize_aws_json_1_0(value["tags"])
    return out
