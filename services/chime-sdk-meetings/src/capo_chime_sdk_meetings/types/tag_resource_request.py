"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_meetings.types.amazon_resource_name
    import capo_chime_sdk_meetings.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: (
        "capo_chime_sdk_meetings.types.amazon_resource_name.AmazonResourceName"
    )
    """<p>The ARN of the resource.</p>"""
    tags: "capo_chime_sdk_meetings.types.tag_list.TagList"
    """<p>Lists the requested tags.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_chime_sdk_meetings.types.tag_list

    out["Tags"] = capo_chime_sdk_meetings.types.tag_list._serialize_json(value["tags"])
    return out
