"""Generated from Smithy shape ``com.amazonaws.omics#SequenceInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.generated_from


class SequenceInformation(TypedDict, closed=True):
    total_read_count: NotRequired["int"]
    """<p>The sequence's total read count.</p>"""
    total_base_count: NotRequired["int"]
    """<p>The sequence's total base count.</p>"""
    generated_from: NotRequired["capo_omics.types.generated_from.GeneratedFrom"]
    """<p>Where the sequence originated.</p>"""
    alignment: NotRequired["str"]
    """<p>The sequence's alignment setting.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SequenceInformation:
    out: SequenceInformation = {}  # type: ignore[typeddict-item]
    if data.get("totalReadCount") is not None:
        out["total_read_count"] = data["totalReadCount"]
    if data.get("totalBaseCount") is not None:
        out["total_base_count"] = data["totalBaseCount"]
    if data.get("generatedFrom") is not None:
        out["generated_from"] = data["generatedFrom"]
    if data.get("alignment") is not None:
        out["alignment"] = data["alignment"]
    return out
