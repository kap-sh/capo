"""Generated from Smithy shape ``com.amazonaws.m2#DataSetImportItem``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_m2.types.data_set
    import capo_m2.types.external_location


class DataSetImportItem(TypedDict, closed=True):
    data_set: "capo_m2.types.data_set.DataSet"
    """<p>The data set.</p>"""
    external_location: "capo_m2.types.external_location.ExternalLocation"
    """<p>The location of the data set.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DataSetImportItem) -> dict:
    out: dict = {}
    import capo_m2.types.data_set

    out["dataSet"] = capo_m2.types.data_set._serialize_json(value["data_set"])
    import capo_m2.types.external_location

    out["externalLocation"] = capo_m2.types.external_location._serialize_json(
        value["external_location"]
    )
    return out
