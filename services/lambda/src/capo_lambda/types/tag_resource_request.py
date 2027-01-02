"""Generated from Smithy shape ``com.amazonaws.lambda#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.taggable_resource
    import capo_lambda.types.tags


class TagResourceRequest(TypedDict, closed=True):
    resource: "capo_lambda.types.taggable_resource.TaggableResource"
    """<p>The resource's Amazon Resource Name (ARN). Note: Lambda does not support adding tags to versions or aliases, for example function versions or function aliases.</p>"""
    tags: "capo_lambda.types.tags.Tags"
    """<p>A list of tags to apply to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_lambda.types.tags

    out["Tags"] = capo_lambda.types.tags._serialize_json(value["tags"])
    return out
