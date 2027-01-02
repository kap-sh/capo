"""Generated from Smithy shape ``com.amazonaws.supportauthz#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_supportauthz.types.arn
    import capo_supportauthz.types.tags


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_supportauthz.types.arn.Arn"
    """<p>The ARN of the resource to tag.</p>"""
    tags: "capo_supportauthz.types.tags.Tags"
    """<p>The tags to add to the resource. Maximum of 50 tags.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    import capo_supportauthz.types.tags

    out["tags"] = capo_supportauthz.types.tags._serialize_json(value["tags"])
    return out
