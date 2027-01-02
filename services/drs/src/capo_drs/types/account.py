"""Generated from Smithy shape ``com.amazonaws.drs#Account``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.account_id


class Account(TypedDict, closed=True):
    account_id: NotRequired["capo_drs.types.account_id.AccountID"]
    """<p>Account ID of AWS account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Account:
    out: Account = {}  # type: ignore[typeddict-item]
    if data.get("accountID") is not None:
        out["account_id"] = data["accountID"]
    return out
