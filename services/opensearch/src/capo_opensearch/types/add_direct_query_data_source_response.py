"""Generated from Smithy shape ``com.amazonaws.opensearch#AddDirectQueryDataSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.string


class AddDirectQueryDataSourceResponse(TypedDict, closed=True):
    data_source_arn: NotRequired["capo_opensearch.types.string.String"]
    """<p> The unique, system-generated identifier that represents the data source. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddDirectQueryDataSourceResponse:
    out: AddDirectQueryDataSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataSourceArn") is not None:
        out["data_source_arn"] = data["DataSourceArn"]
    return out
