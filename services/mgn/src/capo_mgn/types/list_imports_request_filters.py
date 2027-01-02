"""Generated from Smithy shape ``com.amazonaws.mgn#ListImportsRequestFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.import_i_ds_filter


class ListImportsRequestFilters(TypedDict, closed=True):
    import_i_ds: NotRequired["capo_mgn.types.import_i_ds_filter.ImportIDsFilter"]
    """<p>List imports request filters import IDs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListImportsRequestFilters) -> dict:
    out: dict = {}
    if "import_i_ds" in value:
        import capo_mgn.types.import_i_ds_filter

        out["importIDs"] = capo_mgn.types.import_i_ds_filter._serialize_json(
            value["import_i_ds"]
        )
    return out
