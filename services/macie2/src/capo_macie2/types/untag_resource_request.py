"""Generated from Smithy shape ``com.amazonaws.macie2#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of__string
    import capo_macie2.types.__string


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_macie2.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tag_keys: NotRequired["capo_macie2.types.__list_of__string.__listOf__string"]
    """<p>One or more tags (keys) to remove from the resource. In an HTTP request to remove multiple tags, append the tagKeys parameter and argument for each tag to remove, separated by an ampersand (&amp;).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
