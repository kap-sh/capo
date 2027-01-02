"""Generated from Smithy shape ``com.amazonaws.mgn#ListConnectorsRequestFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.connector_i_ds_filter


class ListConnectorsRequestFilters(TypedDict, closed=True):
    connector_i_ds: NotRequired[
        "capo_mgn.types.connector_i_ds_filter.ConnectorIDsFilter"
    ]
    """<p>List Connectors Request Filters connector IDs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListConnectorsRequestFilters) -> dict:
    out: dict = {}
    if "connector_i_ds" in value:
        import capo_mgn.types.connector_i_ds_filter

        out["connectorIDs"] = capo_mgn.types.connector_i_ds_filter._serialize_json(
            value["connector_i_ds"]
        )
    return out
