"""Generated from Smithy shape ``com.amazonaws.qconnect#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.arn
    import capo_qconnect.types.tags


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_qconnect.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tags: "capo_qconnect.types.tags.Tags"
    """<p>The tags used to organize, track, or control access for this resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_qconnect.types.tags

    out["tags"] = capo_qconnect.types.tags._serialize_json(value["tags"])
    return out
