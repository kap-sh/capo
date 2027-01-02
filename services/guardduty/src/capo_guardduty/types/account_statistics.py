"""Generated from Smithy shape ``com.amazonaws.guardduty#AccountStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.integer
    import capo_guardduty.types.string
    import capo_guardduty.types.timestamp


class AccountStatistics(TypedDict, closed=True):
    account_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The ID of the Amazon Web Services account.</p>"""
    last_generated_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp at which the finding for this account was last generated.</p>"""
    total_findings: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>The total number of findings associated with an account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountStatistics:
    out: AccountStatistics = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("lastGeneratedAt") is not None:
        import capo_guardduty.types.timestamp

        out["last_generated_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["lastGeneratedAt"]
        )
    if data.get("totalFindings") is not None:
        out["total_findings"] = data["totalFindings"]
    return out
