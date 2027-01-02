"""Generated from Smithy shape ``com.amazonaws.omics#GetReferenceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.range
    import capo_omics.types.reference_file
    import capo_omics.types.reference_id
    import capo_omics.types.reference_store_id


class GetReferenceRequest(TypedDict, closed=True):
    id: "capo_omics.types.reference_id.ReferenceId"
    """<p>The reference's ID.</p>"""
    reference_store_id: "capo_omics.types.reference_store_id.ReferenceStoreId"
    """<p>The reference's store ID.</p>"""
    range: NotRequired["capo_omics.types.range.Range"]
    """<p>The range to retrieve.</p>"""
    part_number: "int"
    """<p>The part number to retrieve.</p>"""
    file: NotRequired["capo_omics.types.reference_file.ReferenceFile"]
    """<p>The file to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetReferenceRequest) -> dict:
    out: dict = {}
    return out
