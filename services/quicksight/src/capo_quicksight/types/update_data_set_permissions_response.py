"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateDataSetPermissionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.resource_id
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class UpdateDataSetPermissionsResponse(TypedDict, closed=True):
    data_set_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the dataset.</p>"""
    data_set_id: NotRequired["capo_quicksight.types.resource_id.ResourceId"]
    """<p>The ID for the dataset whose permissions you want to update. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDataSetPermissionsResponse:
    out: UpdateDataSetPermissionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataSetArn") is not None:
        out["data_set_arn"] = data["DataSetArn"]
    if data.get("DataSetId") is not None:
        out["data_set_id"] = data["DataSetId"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
