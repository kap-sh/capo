"""Generated from Smithy shape ``com.amazonaws.qbusiness#StopDataSourceSyncJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.data_source_id
    import capo_qbusiness.types.index_id


class StopDataSourceSyncJobRequest(TypedDict, closed=True):
    data_source_id: "capo_qbusiness.types.data_source_id.DataSourceId"
    """<p> The identifier of the data source connector. </p>"""
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the Amazon Q Business application that the data source is connected to.</p>"""
    index_id: "capo_qbusiness.types.index_id.IndexId"
    """<p>The identifier of the index used with the Amazon Q Business data source connector.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StopDataSourceSyncJobRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> StopDataSourceSyncJobRequest:
    out: StopDataSourceSyncJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("dataSourceId") is not None:
        out["data_source_id"] = data["dataSourceId"]
    else:
        out["data_source_id"] = ""
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("indexId") is not None:
        out["index_id"] = data["indexId"]
    else:
        out["index_id"] = ""
    return out
