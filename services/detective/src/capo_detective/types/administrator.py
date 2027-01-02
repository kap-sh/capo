"""Generated from Smithy shape ``com.amazonaws.detective#Administrator``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.account_id
    import capo_detective.types.graph_arn
    import capo_detective.types.timestamp


class Administrator(TypedDict, closed=True):
    account_id: NotRequired["capo_detective.types.account_id.AccountId"]
    """<p>The Amazon Web Services account identifier of the Detective administrator account for the organization.</p>"""
    graph_arn: NotRequired["capo_detective.types.graph_arn.GraphArn"]
    """<p>The ARN of the organization behavior graph.</p>"""
    delegation_time: NotRequired["capo_detective.types.timestamp.Timestamp"]
    """<p>The date and time when the Detective administrator account was enabled. The value is an ISO8601 formatted string. For example, <code>2021-08-18T16:35:56.284Z</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Administrator:
    out: Administrator = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("GraphArn") is not None:
        out["graph_arn"] = data["GraphArn"]
    if data.get("DelegationTime") is not None:
        import capo_detective.types.timestamp

        out["delegation_time"] = capo_detective.types.timestamp._deserialize_json(
            data["DelegationTime"]
        )
    return out
