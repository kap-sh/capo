"""Generated from Smithy shape ``com.amazonaws.pinpointemail#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.amazon_resource_name
    import capo_pinpoint_email.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_pinpoint_email.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of the resource that you want to add one or more tags to.</p>"""
    tags: "capo_pinpoint_email.types.tag_list.TagList"
    """<p>A list of the tags that you want to add to the resource. A tag consists of a required tag key (<code>Key</code>) and an associated tag value (<code>Value</code>). The maximum length of a tag key is 128 characters. The maximum length of a tag value is 256 characters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_pinpoint_email.types.tag_list

    out["Tags"] = capo_pinpoint_email.types.tag_list._serialize_json(value["tags"])
    return out
