"""Generated from Smithy shape ``com.amazonaws.scheduler#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_scheduler.types.tag_list
    import capo_scheduler.types.tag_resource_arn


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_scheduler.types.tag_resource_arn.TagResourceArn"
    """<p>The Amazon Resource Name (ARN) of the schedule group that you are adding tags to.</p>"""
    tags: "capo_scheduler.types.tag_list.TagList"
    """<p>The list of tags to associate with the schedule group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    import capo_scheduler.types.tag_list

    out["Tags"] = capo_scheduler.types.tag_list._serialize_json(value["tags"])
    return out
