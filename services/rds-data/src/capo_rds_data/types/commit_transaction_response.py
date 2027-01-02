"""Generated from Smithy shape ``com.amazonaws.rdsdata#CommitTransactionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds_data.types.transaction_status


class CommitTransactionResponse(TypedDict, closed=True):
    transaction_status: NotRequired[
        "capo_rds_data.types.transaction_status.TransactionStatus"
    ]
    """<p>The status of the commit operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CommitTransactionResponse:
    out: CommitTransactionResponse = {}  # type: ignore[typeddict-item]
    if data.get("transactionStatus") is not None:
        out["transaction_status"] = data["transactionStatus"]
    return out
