"""Generated from Smithy shape ``com.amazonaws.pipes#TagResourceRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pipes.types.pipe_arn
    import capo_pipes.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_pipes.types.pipe_arn.PipeArn"
    """<p>The ARN of the pipe.</p>"""
    tags: "capo_pipes.types.tag_map.TagMap"
    """<p>The list of key-value pairs associated with the pipe.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_pipes.types.tag_map

    out["tags"] = capo_pipes.types.tag_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: TagResourceRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        import capo_pipes.types.tag_map

        out["tags"] = capo_pipes.types.tag_map._redact_sensitive(value["tags"])
    return out
