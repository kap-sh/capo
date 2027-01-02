"""Generated from Smithy shape ``com.amazonaws.lakeformation#ExtendTransactionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.transaction_id_string


class ExtendTransactionRequest(TypedDict, closed=True):
    transaction_id: NotRequired[
        "capo_lakeformation.types.transaction_id_string.TransactionIdString"
    ]
    """<p>The transaction to extend.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExtendTransactionRequest) -> dict:
    out: dict = {}
    if "transaction_id" in value:
        out["TransactionId"] = value["transaction_id"]
    return out
