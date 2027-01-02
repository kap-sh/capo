"""Generated from Smithy shape ``com.amazonaws.mgn#ManagedAccount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.account_id


class ManagedAccount(TypedDict, closed=True):
    account_id: NotRequired["capo_mgn.types.account_id.AccountID"]
    """<p>Managed account, account ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ManagedAccount:
    out: ManagedAccount = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    return out
