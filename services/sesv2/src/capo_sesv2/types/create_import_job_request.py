"""Generated from Smithy shape ``com.amazonaws.sesv2#CreateImportJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.import_data_source
    import capo_sesv2.types.import_destination


class CreateImportJobRequest(TypedDict, closed=True):
    import_destination: "capo_sesv2.types.import_destination.ImportDestination"
    """<p>The destination for the import job.</p>"""
    import_data_source: "capo_sesv2.types.import_data_source.ImportDataSource"
    """<p>The data source for the import job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateImportJobRequest) -> dict:
    out: dict = {}
    import capo_sesv2.types.import_destination

    out["ImportDestination"] = capo_sesv2.types.import_destination._serialize_json(
        value["import_destination"]
    )
    import capo_sesv2.types.import_data_source

    out["ImportDataSource"] = capo_sesv2.types.import_data_source._serialize_json(
        value["import_data_source"]
    )
    return out
