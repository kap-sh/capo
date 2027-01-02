"""Generated from Smithy shape ``com.amazonaws.mturk#BonusPayment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.currency_amount
    import capo_mturk.types.customer_id
    import capo_mturk.types.entity_id
    import capo_mturk.types.string
    import capo_mturk.types.timestamp


class BonusPayment(TypedDict, closed=True):
    worker_id: NotRequired["capo_mturk.types.customer_id.CustomerId"]
    """<p>The ID of the Worker to whom the bonus was paid.</p>"""
    bonus_amount: NotRequired["capo_mturk.types.currency_amount.CurrencyAmount"]
    assignment_id: NotRequired["capo_mturk.types.entity_id.EntityId"]
    """<p>The ID of the assignment associated with this bonus payment.</p>"""
    reason: NotRequired["capo_mturk.types.string.String"]
    """<p>The Reason text given when the bonus was granted, if any.</p>"""
    grant_time: NotRequired["capo_mturk.types.timestamp.Timestamp"]
    """<p>The date and time of when the bonus was granted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BonusPayment:
    out: BonusPayment = {}  # type: ignore[typeddict-item]
    if data.get("WorkerId") is not None:
        out["worker_id"] = data["WorkerId"]
    if data.get("BonusAmount") is not None:
        out["bonus_amount"] = data["BonusAmount"]
    if data.get("AssignmentId") is not None:
        out["assignment_id"] = data["AssignmentId"]
    if data.get("Reason") is not None:
        out["reason"] = data["Reason"]
    if data.get("GrantTime") is not None:
        import capo_mturk.types.timestamp

        out["grant_time"] = capo_mturk.types.timestamp._deserialize_aws_json_1_1(
            data["GrantTime"]
        )
    return out
