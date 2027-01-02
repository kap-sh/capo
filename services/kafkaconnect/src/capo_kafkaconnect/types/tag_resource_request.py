"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__string
    import capo_kafkaconnect.types.tags


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_kafkaconnect.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the resource to which you want to attach tags.</p>"""
    tags: "capo_kafkaconnect.types.tags.Tags"
    """<p>The tags that you want to attach to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_kafkaconnect.types.tags

    out["tags"] = capo_kafkaconnect.types.tags._serialize_json(value["tags"])
    return out
