"""Generated from Smithy shape ``com.amazonaws.scheduler#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_scheduler.types.tag_resource_arn


class ListTagsForResourceInput(TypedDict, closed=True):
    resource_arn: "capo_scheduler.types.tag_resource_arn.TagResourceArn"
    """<p>The ARN of the EventBridge Scheduler resource for which you want to view tags.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTagsForResourceInput:
    out: ListTagsForResourceInput = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    else:
        out["resource_arn"] = ""
    return out
