"""Generated from Smithy shape ``com.amazonaws.macie2#AccountDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class AccountDetail(TypedDict, closed=True):
    account_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Web Services account ID for the account.</p>"""
    email: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The email address for the account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AccountDetail) -> dict:
    out: dict = {}
    if "account_id" in value:
        out["accountId"] = value["account_id"]
    if "email" in value:
        out["email"] = value["email"]
    return out
