"""Generated from Smithy shape ``com.amazonaws.guardduty#UnprocessedAccount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_id
    import capo_guardduty.types.string


class UnprocessedAccount(TypedDict, closed=True):
    account_id: NotRequired["capo_guardduty.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID.</p>"""
    result: NotRequired["capo_guardduty.types.string.String"]
    """<p>A reason why the account hasn't been processed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnprocessedAccount:
    out: UnprocessedAccount = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("result") is not None:
        out["result"] = data["result"]
    return out
