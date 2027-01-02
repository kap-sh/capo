"""Generated from Smithy shape ``com.amazonaws.macie2#ObjectLevelStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__long


class ObjectLevelStatistics(TypedDict, closed=True):
    file_type: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total storage size (in bytes) or number of objects that Amazon Macie can't analyze because the objects don't have a file name extension for a supported file or storage format.</p>"""
    storage_class: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total storage size (in bytes) or number of objects that Amazon Macie can't analyze because the objects use an unsupported storage class.</p>"""
    total: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total storage size (in bytes) or number of objects that Amazon Macie can't analyze because the objects use an unsupported storage class or don't have a file name extension for a supported file or storage format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ObjectLevelStatistics:
    out: ObjectLevelStatistics = {}  # type: ignore[typeddict-item]
    if data.get("fileType") is not None:
        out["file_type"] = data["fileType"]
    if data.get("storageClass") is not None:
        out["storage_class"] = data["storageClass"]
    if data.get("total") is not None:
        out["total"] = data["total"]
    return out
