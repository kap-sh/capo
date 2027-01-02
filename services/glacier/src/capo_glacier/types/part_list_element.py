"""Generated from Smithy shape ``com.amazonaws.glacier#PartListElement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.string


class PartListElement(TypedDict, closed=True):
    range_in_bytes: NotRequired["capo_glacier.types.string.string"]
    """<p>The byte range of a part, inclusive of the upper value of the range.</p>"""
    sha256_tree_hash: NotRequired["capo_glacier.types.string.string"]
    """<p>The SHA256 tree hash value that Amazon Glacier calculated for the part. This field is never <code>null</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PartListElement:
    out: PartListElement = {}  # type: ignore[typeddict-item]
    if data.get("RangeInBytes") is not None:
        out["range_in_bytes"] = data["RangeInBytes"]
    if data.get("SHA256TreeHash") is not None:
        out["sha256_tree_hash"] = data["SHA256TreeHash"]
    return out
