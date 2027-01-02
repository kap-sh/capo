"""Generated from Smithy shape ``com.amazonaws.guardduty#UsageTopAccountResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_id
    import capo_guardduty.types.total


class UsageTopAccountResult(TypedDict, closed=True):
    account_id: NotRequired["capo_guardduty.types.account_id.AccountId"]
    """<p>The unique account ID.</p>"""
    total: NotRequired["capo_guardduty.types.total.Total"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UsageTopAccountResult:
    out: UsageTopAccountResult = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("total") is not None:
        import capo_guardduty.types.total

        out["total"] = capo_guardduty.types.total._deserialize_json(data["total"])
    return out
