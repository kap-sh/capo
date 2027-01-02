"""Generated from Smithy shape ``com.amazonaws.omics#ListAnnotationStoresFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.store_status


class ListAnnotationStoresFilter(TypedDict, closed=True):
    status: NotRequired["capo_omics.types.store_status.StoreStatus"]
    """<p>A status to filter on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListAnnotationStoresFilter) -> dict:
    out: dict = {}
    if "status" in value:
        out["status"] = value["status"]
    return out
