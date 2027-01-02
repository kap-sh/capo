"""Generated from Smithy shape ``com.amazonaws.omics#ETag``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.e_tag_algorithm


class ETag(TypedDict, closed=True):
    algorithm: NotRequired["capo_omics.types.e_tag_algorithm.ETagAlgorithm"]
    """<p>The algorithm used to calculate the read set’s ETag(s).</p>"""
    source1: NotRequired["str"]
    """<p>The ETag hash calculated on Source1 of the read set.</p>"""
    source2: NotRequired["str"]
    """<p>The ETag hash calculated on Source2 of the read set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ETag:
    out: ETag = {}  # type: ignore[typeddict-item]
    if data.get("algorithm") is not None:
        out["algorithm"] = data["algorithm"]
    if data.get("source1") is not None:
        out["source1"] = data["source1"]
    if data.get("source2") is not None:
        out["source2"] = data["source2"]
    return out
