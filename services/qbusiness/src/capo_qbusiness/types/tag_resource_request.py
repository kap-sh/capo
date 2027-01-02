"""Generated from Smithy shape ``com.amazonaws.qbusiness#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.amazon_resource_name
    import capo_qbusiness.types.tags


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_qbusiness.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of the Amazon Q Business application or data source to tag.</p>"""
    tags: "capo_qbusiness.types.tags.Tags"
    """<p>A list of tag keys to add to the Amazon Q Business application or data source. If a tag already exists, the existing value is replaced with the new value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_qbusiness.types.tags

    out["tags"] = capo_qbusiness.types.tags._serialize_json(value["tags"])
    return out
