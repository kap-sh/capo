"""Generated from Smithy shape ``com.amazonaws.connecthealth#ListTagsForResourceInput``."""

from typing_extensions import TypedDict


class ListTagsForResourceInput(TypedDict, closed=True):
    resource_arn: "str"
    """<p>The ARN of the resource to list tags for</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    return out
