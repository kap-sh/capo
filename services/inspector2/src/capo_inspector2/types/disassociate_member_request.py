"""Generated from Smithy shape ``com.amazonaws.inspector2#DisassociateMemberRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.account_id


class DisassociateMemberRequest(TypedDict, closed=True):
    account_id: "capo_inspector2.types.account_id.AccountId"
    """<p>The Amazon Web Services account ID of the member account to disassociate.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateMemberRequest) -> dict:
    out: dict = {}
    out["accountId"] = value["account_id"]
    return out
