"""Generated from Smithy shape ``com.amazonaws.detective#UnprocessedAccount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.account_id
    import capo_detective.types.unprocessed_reason


class UnprocessedAccount(TypedDict, closed=True):
    account_id: NotRequired["capo_detective.types.account_id.AccountId"]
    """<p>The Amazon Web Services account identifier of the member account that was not processed.</p>"""
    reason: NotRequired["capo_detective.types.unprocessed_reason.UnprocessedReason"]
    """<p>The reason that the member account request could not be processed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnprocessedAccount:
    out: UnprocessedAccount = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("Reason") is not None:
        out["reason"] = data["Reason"]
    return out
