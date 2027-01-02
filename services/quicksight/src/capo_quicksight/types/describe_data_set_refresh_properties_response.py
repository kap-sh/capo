"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeDataSetRefreshPropertiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.data_set_refresh_properties
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DescribeDataSetRefreshPropertiesResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    data_set_refresh_properties: NotRequired[
        "capo_quicksight.types.data_set_refresh_properties.DataSetRefreshProperties"
    ]
    """<p>The dataset refresh properties.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDataSetRefreshPropertiesResponse:
    out: DescribeDataSetRefreshPropertiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("DataSetRefreshProperties") is not None:
        import capo_quicksight.types.data_set_refresh_properties

        out["data_set_refresh_properties"] = (
            capo_quicksight.types.data_set_refresh_properties._deserialize_json(
                data["DataSetRefreshProperties"]
            )
        )
    return out
