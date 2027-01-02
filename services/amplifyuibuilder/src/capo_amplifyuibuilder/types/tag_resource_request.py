"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.tags


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "str"
    """<p>The Amazon Resource Name (ARN) to use to tag a resource.</p>"""
    tags: "capo_amplifyuibuilder.types.tags.Tags"
    """<p>A list of tag key value pairs for a specified Amazon Resource Name (ARN).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_amplifyuibuilder.types.tags

    out["tags"] = capo_amplifyuibuilder.types.tags._serialize_json(value["tags"])
    return out
