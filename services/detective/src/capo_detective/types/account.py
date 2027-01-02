"""Generated from Smithy shape ``com.amazonaws.detective#Account``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_detective.types.account_id
    import capo_detective.types.email_address


class Account(TypedDict, closed=True):
    account_id: "capo_detective.types.account_id.AccountId"
    """<p>The account identifier of the Amazon Web Services account.</p>"""
    email_address: "capo_detective.types.email_address.EmailAddress"
    """<p>The Amazon Web Services account root user email address for the Amazon Web Services account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Account) -> dict:
    out: dict = {}
    out["AccountId"] = value["account_id"]
    out["EmailAddress"] = value["email_address"]
    return out


def _redact_sensitive(value: Account) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "email_address" in value:
        out["email_address"] = "*** Sensitive Data Redacted ***"
    return out
