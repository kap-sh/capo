"""Generated from Smithy shape ``com.amazonaws.securityhub#AccountDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.account_id
    import capo_securityhub.types.non_empty_string


class AccountDetails(TypedDict, closed=True):
    account_id: NotRequired["capo_securityhub.types.account_id.AccountId"]
    """<p>The ID of an Amazon Web Services account.</p>"""
    email: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The email of an Amazon Web Services account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AccountDetails) -> dict:
    out: dict = {}
    if "account_id" in value:
        out["AccountId"] = value["account_id"]
    if "email" in value:
        out["Email"] = value["email"]
    return out
