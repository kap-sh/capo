"""Generated from Smithy shape ``com.amazonaws.context#PathSegment``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.path_segment_id_value
    import capo_context.types.path_segment_value


class PathSegment(TypedDict, closed=True):
    level: "capo_context.types.path_segment_value.PathSegmentValue"
    """<p>The hierarchy level name for this segment (for example, "database", "table"). Non-blank, no whitespace.</p>"""
    id: "capo_context.types.path_segment_id_value.PathSegmentIdValue"
    """<p>The ID of the resource at this level. Non-blank. Can contain spaces, backticks, and <code>%</code> (it is a resource name), but no control characters. AWS Context matches it exactly.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PathSegment) -> dict:
    out: dict = {}
    out["level"] = value["level"]
    out["id"] = value["id"]
    return out


def _deserialize_cbor(data: dict) -> PathSegment:
    out: PathSegment = {}  # type: ignore[typeddict-item]
    if data.get("level") is not None:
        out["level"] = data["level"]
    else:
        out["level"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
