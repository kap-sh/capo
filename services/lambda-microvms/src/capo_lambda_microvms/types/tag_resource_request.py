"""Generated from Smithy shape ``com.amazonaws.lambdamicrovms#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda_microvms.types.taggable_resource
    import capo_lambda_microvms.types.tags


class TagResourceRequest(TypedDict, closed=True):
    resource: "capo_lambda_microvms.types.taggable_resource.TaggableResource"
    """<p>The ARN of the resource to tag.</p>"""
    tags: "capo_lambda_microvms.types.tags.Tags"
    """<p>The key-value pairs of tags to add to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_lambda_microvms.types.tags

    out["Tags"] = capo_lambda_microvms.types.tags._serialize_json(value["tags"])
    return out
