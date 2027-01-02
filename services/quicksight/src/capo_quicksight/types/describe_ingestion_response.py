"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeIngestionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.ingestion
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DescribeIngestionResponse(TypedDict, closed=True):
    ingestion: NotRequired["capo_quicksight.types.ingestion.Ingestion"]
    """<p>Information about the ingestion.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeIngestionResponse:
    out: DescribeIngestionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Ingestion") is not None:
        import capo_quicksight.types.ingestion

        out["ingestion"] = capo_quicksight.types.ingestion._deserialize_json(
            data["Ingestion"]
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
