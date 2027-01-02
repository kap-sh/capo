"""Generated from Smithy shape ``com.amazonaws.wickr#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.network_resource_arn
    import capo_wickr.types.network_tags


class TagResourceRequest(TypedDict, closed=True):
    arn: "capo_wickr.types.network_resource_arn.NetworkResourceArn"
    """<p>The Amazon Resource Name (ARN) of the network to tag. For example, <code>arn:aws:wickr:us-east-1:123456789012:network/12345678</code>.</p>"""
    tags: "capo_wickr.types.network_tags.NetworkTags"
    """<p>The tag key-value pairs to add or update.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_wickr.types.network_tags

    out["tags"] = capo_wickr.types.network_tags._serialize_json(value["tags"])
    return out
