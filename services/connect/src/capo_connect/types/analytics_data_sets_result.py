"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDataSetsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.data_set_id
    import capo_connect.types.string


class AnalyticsDataSetsResult(TypedDict, closed=True):
    data_set_id: NotRequired["capo_connect.types.data_set_id.DataSetId"]
    """<p>The identifier of the dataset.</p>"""
    data_set_name: NotRequired["capo_connect.types.string.String"]
    """<p>The name of the dataset.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalyticsDataSetsResult:
    out: AnalyticsDataSetsResult = {}  # type: ignore[typeddict-item]
    if data.get("DataSetId") is not None:
        out["data_set_id"] = data["DataSetId"]
    if data.get("DataSetName") is not None:
        out["data_set_name"] = data["DataSetName"]
    return out
