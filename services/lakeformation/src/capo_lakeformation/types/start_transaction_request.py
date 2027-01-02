"""Generated from Smithy shape ``com.amazonaws.lakeformation#StartTransactionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.transaction_type


class StartTransactionRequest(TypedDict, closed=True):
    transaction_type: NotRequired[
        "capo_lakeformation.types.transaction_type.TransactionType"
    ]
    """<p>Indicates whether this transaction should be read only or read and write. Writes made using a read-only transaction ID will be rejected. Read-only transactions do not need to be committed. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartTransactionRequest) -> dict:
    out: dict = {}
    if "transaction_type" in value:
        import capo_lakeformation.types.transaction_type

        out["TransactionType"] = (
            capo_lakeformation.types.transaction_type._serialize_json(
                value["transaction_type"]
            )
        )
    return out
