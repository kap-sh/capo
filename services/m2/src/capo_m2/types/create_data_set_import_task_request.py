"""Generated from Smithy shape ``com.amazonaws.m2#CreateDataSetImportTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_m2.types.client_token
    import capo_m2.types.data_set_import_config
    import capo_m2.types.identifier


class CreateDataSetImportTaskRequest(TypedDict, closed=True):
    application_id: "capo_m2.types.identifier.Identifier"
    """<p>The unique identifier of the application for which you want to import data sets.</p>"""
    import_config: "capo_m2.types.data_set_import_config.DataSetImportConfig"
    """<p>The data set import task configuration.</p>"""
    client_token: NotRequired["capo_m2.types.client_token.ClientToken"]
    """<p> Unique, case-sensitive identifier you provide to ensure the idempotency of the request to create a data set import. The service generates the clientToken when the API call is triggered. The token expires after one hour, so if you retry the API within this timeframe with the same clientToken, you will get the same response. The service also handles deleting the clientToken after it expires. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDataSetImportTaskRequest) -> dict:
    out: dict = {}
    import capo_m2.types.data_set_import_config

    out["importConfig"] = capo_m2.types.data_set_import_config._serialize_json(
        value["import_config"]
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
