"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#MetadataTransferJobProgress``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.integer


class MetadataTransferJobProgress(TypedDict, closed=True):
    total_count: NotRequired["capo_iottwinmaker.types.integer.Integer"]
    """<p>The total count. [of what]</p>"""
    succeeded_count: NotRequired["capo_iottwinmaker.types.integer.Integer"]
    """<p>The succeeded count.</p>"""
    skipped_count: NotRequired["capo_iottwinmaker.types.integer.Integer"]
    """<p>The skipped count.</p>"""
    failed_count: NotRequired["capo_iottwinmaker.types.integer.Integer"]
    """<p>The failed count.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MetadataTransferJobProgress:
    out: MetadataTransferJobProgress = {}  # type: ignore[typeddict-item]
    if data.get("totalCount") is not None:
        out["total_count"] = data["totalCount"]
    if data.get("succeededCount") is not None:
        out["succeeded_count"] = data["succeededCount"]
    if data.get("skippedCount") is not None:
        out["skipped_count"] = data["skippedCount"]
    if data.get("failedCount") is not None:
        out["failed_count"] = data["failedCount"]
    return out
