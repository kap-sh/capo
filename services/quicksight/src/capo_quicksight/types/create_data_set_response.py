"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateDataSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.resource_id
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class CreateDataSetResponse(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the dataset.</p>"""
    data_set_id: NotRequired["capo_quicksight.types.resource_id.ResourceId"]
    """<p>The ID for the dataset that you want to create. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p>"""
    ingestion_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The ARN for the ingestion, which is triggered as a result of dataset creation if the import mode is SPICE.</p>"""
    ingestion_id: NotRequired["capo_quicksight.types.resource_id.ResourceId"]
    """<p>The ID of the ingestion, which is triggered as a result of dataset creation if the import mode is SPICE.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateDataSetResponse:
    out: CreateDataSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("DataSetId") is not None:
        out["data_set_id"] = data["DataSetId"]
    if data.get("IngestionArn") is not None:
        out["ingestion_arn"] = data["IngestionArn"]
    if data.get("IngestionId") is not None:
        out["ingestion_id"] = data["IngestionId"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
