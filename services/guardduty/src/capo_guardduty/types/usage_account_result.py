"""Generated from Smithy shape ``com.amazonaws.guardduty#UsageAccountResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_id
    import capo_guardduty.types.total


class UsageAccountResult(TypedDict, closed=True):
    account_id: NotRequired["capo_guardduty.types.account_id.AccountId"]
    """<p>The Account ID that generated usage.</p>"""
    total: NotRequired["capo_guardduty.types.total.Total"]
    """<p>Represents the total of usage for the Account ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UsageAccountResult:
    out: UsageAccountResult = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("total") is not None:
        import capo_guardduty.types.total

        out["total"] = capo_guardduty.types.total._deserialize_json(data["total"])
    return out
