"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeDataSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.data_source
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DescribeDataSourceResponse(TypedDict, closed=True):
    data_source: NotRequired["capo_quicksight.types.data_source.DataSource"]
    """<p>The information on the data source.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDataSourceResponse:
    out: DescribeDataSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataSource") is not None:
        import capo_quicksight.types.data_source

        out["data_source"] = capo_quicksight.types.data_source._deserialize_json(
            data["DataSource"]
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
