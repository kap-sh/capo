"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateIngestionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.ingestion_id
    import capo_quicksight.types.ingestion_status
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class CreateIngestionResponse(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) for the data ingestion.</p>"""
    ingestion_id: NotRequired["capo_quicksight.types.ingestion_id.IngestionId"]
    """<p>An ID for the ingestion.</p>"""
    ingestion_status: NotRequired[
        "capo_quicksight.types.ingestion_status.IngestionStatus"
    ]
    """<p>The ingestion status.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateIngestionResponse:
    out: CreateIngestionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("IngestionId") is not None:
        out["ingestion_id"] = data["IngestionId"]
    if data.get("IngestionStatus") is not None:
        import capo_quicksight.types.ingestion_status

        out["ingestion_status"] = (
            capo_quicksight.types.ingestion_status._deserialize_json(
                data["IngestionStatus"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
