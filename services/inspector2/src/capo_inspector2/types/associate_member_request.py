"""Generated from Smithy shape ``com.amazonaws.inspector2#AssociateMemberRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.account_id


class AssociateMemberRequest(TypedDict, closed=True):
    account_id: "capo_inspector2.types.account_id.AccountId"
    """<p>The Amazon Web Services account ID of the member account to be associated.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateMemberRequest) -> dict:
    out: dict = {}
    out["accountId"] = value["account_id"]
    return out
