"""Generated from Smithy shape ``com.amazonaws.lakeformation#TransactionDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.timestamp
    import capo_lakeformation.types.transaction_id_string
    import capo_lakeformation.types.transaction_status


class TransactionDescription(TypedDict, closed=True):
    transaction_id: NotRequired[
        "capo_lakeformation.types.transaction_id_string.TransactionIdString"
    ]
    """<p>The ID of the transaction.</p>"""
    transaction_status: NotRequired[
        "capo_lakeformation.types.transaction_status.TransactionStatus"
    ]
    """<p>A status of ACTIVE, COMMITTED, or ABORTED.</p>"""
    transaction_start_time: NotRequired["capo_lakeformation.types.timestamp.Timestamp"]
    """<p>The time when the transaction started.</p>"""
    transaction_end_time: NotRequired["capo_lakeformation.types.timestamp.Timestamp"]
    """<p>The time when the transaction committed or aborted, if it is not currently active.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TransactionDescription:
    out: TransactionDescription = {}  # type: ignore[typeddict-item]
    if data.get("TransactionId") is not None:
        out["transaction_id"] = data["TransactionId"]
    if data.get("TransactionStatus") is not None:
        import capo_lakeformation.types.transaction_status

        out["transaction_status"] = (
            capo_lakeformation.types.transaction_status._deserialize_json(
                data["TransactionStatus"]
            )
        )
    if data.get("TransactionStartTime") is not None:
        import capo_lakeformation.types.timestamp

        out["transaction_start_time"] = (
            capo_lakeformation.types.timestamp._deserialize_json(
                data["TransactionStartTime"]
            )
        )
    if data.get("TransactionEndTime") is not None:
        import capo_lakeformation.types.timestamp

        out["transaction_end_time"] = (
            capo_lakeformation.types.timestamp._deserialize_json(
                data["TransactionEndTime"]
            )
        )
    return out
