"""Generated from Smithy shape ``com.amazonaws.opensearch#GetDataSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.data_source_description
    import capo_opensearch.types.data_source_name
    import capo_opensearch.types.data_source_status
    import capo_opensearch.types.data_source_type


class GetDataSourceResponse(TypedDict, closed=True):
    data_source_type: NotRequired[
        "capo_opensearch.types.data_source_type.DataSourceType"
    ]
    """<p>The type of data source.</p>"""
    name: NotRequired["capo_opensearch.types.data_source_name.DataSourceName"]
    """<p>The name of the data source.</p>"""
    description: NotRequired[
        "capo_opensearch.types.data_source_description.DataSourceDescription"
    ]
    """<p>A description of the data source.</p>"""
    status: NotRequired["capo_opensearch.types.data_source_status.DataSourceStatus"]
    """<p>The status of the data source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataSourceResponse:
    out: GetDataSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataSourceType") is not None:
        import capo_opensearch.types.data_source_type

        out["data_source_type"] = (
            capo_opensearch.types.data_source_type._deserialize_json(
                data["DataSourceType"]
            )
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        import capo_opensearch.types.data_source_status

        out["status"] = capo_opensearch.types.data_source_status._deserialize_json(
            data["Status"]
        )
    return out
