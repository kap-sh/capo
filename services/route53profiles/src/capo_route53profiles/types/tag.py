"""Generated from Smithy shape ``com.amazonaws.route53profiles#Tag``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.tag_key
    import capo_route53profiles.types.tag_value


class Tag(TypedDict, closed=True):
    key: "capo_route53profiles.types.tag_key.TagKey"
    """<p> Key associated with the <code>Tag</code>. </p>"""
    value: "capo_route53profiles.types.tag_value.TagValue"
    """<p> Value for the Tag. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Tag) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    out["Value"] = value["value"]
    return out
