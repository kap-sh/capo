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
def serialize_json(value: GetReferenceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetReferenceRequest:
    out: GetReferenceRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("referenceStoreId") is not None:
        out["reference_store_id"] = data["referenceStoreId"]
    else:
        out["reference_store_id"] = ""
    if data.get("partNumber") is not None:
        out["part_number"] = data["partNumber"]
    else:
        out["part_number"] = 0
    if data.get("file") is not None:
        out["file"] = data["file"]
    return out
