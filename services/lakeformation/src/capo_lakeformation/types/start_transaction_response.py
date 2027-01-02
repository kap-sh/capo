"""Generated from Smithy shape ``com.amazonaws.lakeformation#StartTransactionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.transaction_id_string


class StartTransactionResponse(TypedDict, closed=True):
    transaction_id: NotRequired[
        "capo_lakeformation.types.transaction_id_string.TransactionIdString"
    ]
    """<p>An opaque identifier for the transaction.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartTransactionResponse:
    out: StartTransactionResponse = {}  # type: ignore[typeddict-item]
    if data.get("TransactionId") is not None:
        out["transaction_id"] = data["TransactionId"]
    return out
