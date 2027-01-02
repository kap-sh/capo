"""Generated from Smithy shape ``com.amazonaws.lakeformation#CommitTransactionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.transaction_status


class CommitTransactionResponse(TypedDict, closed=True):
    transaction_status: NotRequired[
        "capo_lakeformation.types.transaction_status.TransactionStatus"
    ]
    """<p>The status of the transaction.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CommitTransactionResponse:
    out: CommitTransactionResponse = {}  # type: ignore[typeddict-item]
    if data.get("TransactionStatus") is not None:
        import capo_lakeformation.types.transaction_status

        out["transaction_status"] = (
            capo_lakeformation.types.transaction_status._deserialize_json(
                data["TransactionStatus"]
            )
        )
    return out
