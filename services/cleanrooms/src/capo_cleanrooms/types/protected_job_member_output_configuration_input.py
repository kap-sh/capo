"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedJobMemberOutputConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.account_id


class ProtectedJobMemberOutputConfigurationInput(TypedDict, closed=True):
    account_id: "capo_cleanrooms.types.account_id.AccountId"
    """<p> The account ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ProtectedJobMemberOutputConfigurationInput) -> dict:
    out: dict = {}
    out["accountId"] = value["account_id"]
    return out
