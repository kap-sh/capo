"""Generated from Smithy shape ``com.amazonaws.mgn#ListExportsRequestFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.list_exports_request_filters_export_i_ds


class ListExportsRequestFilters(TypedDict, closed=True):
    export_i_ds: NotRequired[
        "capo_mgn.types.list_exports_request_filters_export_i_ds.ListExportsRequestFiltersExportIDs"
    ]
    """<p>List exports request filters export ids.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListExportsRequestFilters) -> dict:
    out: dict = {}
    if "export_i_ds" in value:
        import capo_mgn.types.list_exports_request_filters_export_i_ds

        out["exportIDs"] = (
            capo_mgn.types.list_exports_request_filters_export_i_ds._serialize_json(
                value["export_i_ds"]
            )
        )
    return out
