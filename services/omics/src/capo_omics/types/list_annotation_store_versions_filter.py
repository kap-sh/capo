"""Generated from Smithy shape ``com.amazonaws.omics#ListAnnotationStoreVersionsFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.version_status


class ListAnnotationStoreVersionsFilter(TypedDict, closed=True):
    status: NotRequired["capo_omics.types.version_status.VersionStatus"]
    """<p>The status of an annotation store version.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListAnnotationStoreVersionsFilter) -> dict:
    out: dict = {}
    if "status" in value:
        out["status"] = value["status"]
    return out
