"""Generated from Smithy shape ``com.amazonaws.qbusiness#EligibleDataSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.data_source_id
    import capo_qbusiness.types.index_id


class EligibleDataSource(TypedDict, closed=True):
    index_id: NotRequired["capo_qbusiness.types.index_id.IndexId"]
    """<p>The identifier of the index the data source is attached to.</p>"""
    data_source_id: NotRequired["capo_qbusiness.types.data_source_id.DataSourceId"]
    """<p>The identifier of the data source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EligibleDataSource) -> dict:
    out: dict = {}
    if "index_id" in value:
        out["indexId"] = value["index_id"]
    if "data_source_id" in value:
        out["dataSourceId"] = value["data_source_id"]
    return out


def _deserialize_json(data: dict) -> EligibleDataSource:
    out: EligibleDataSource = {}  # type: ignore[typeddict-item]
    if data.get("indexId") is not None:
        out["index_id"] = data["indexId"]
    if data.get("dataSourceId") is not None:
        out["data_source_id"] = data["dataSourceId"]
    return out
