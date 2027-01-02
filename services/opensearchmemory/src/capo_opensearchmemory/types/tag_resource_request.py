"""Generated from Smithy shape ``com.amazonaws.opensearchmemory#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearchmemory.types.space_arn
    import capo_opensearchmemory.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_opensearchmemory.types.space_arn.SpaceArn"
    """<p>The Amazon Resource Name (ARN) of the space.</p>"""
    tags: "capo_opensearchmemory.types.tag_list.TagList"
    """<p>The tags to add to the space.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_opensearchmemory.types.tag_list

    out["tags"] = capo_opensearchmemory.types.tag_list._serialize_aws_json_1_0(
        value["tags"]
    )
    return out
