"""Generated from Smithy shape ``com.amazonaws.mgn#TagResourceRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.arn
    import capo_mgn.types.tags_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_mgn.types.arn.ARN"
    """<p>Tag resource by ARN.</p>"""
    tags: "capo_mgn.types.tags_map.TagsMap"
    """<p>Tag resource by Tags.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_mgn.types.tags_map

    out["tags"] = capo_mgn.types.tags_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: TagResourceRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
