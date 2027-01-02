"""Generated from Smithy shape ``com.amazonaws.rdsdata#BeginTransactionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds_data.types.id


class BeginTransactionResponse(TypedDict, closed=True):
    transaction_id: NotRequired["capo_rds_data.types.id.Id"]
    """<p>The transaction ID of the transaction started by the call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BeginTransactionResponse:
    out: BeginTransactionResponse = {}  # type: ignore[typeddict-item]
    if data.get("transactionId") is not None:
        out["transaction_id"] = data["transactionId"]
    return out
