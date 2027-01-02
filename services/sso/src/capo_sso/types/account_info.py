"""Generated from Smithy shape ``com.amazonaws.sso#AccountInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso.types.account_id_type
    import capo_sso.types.account_name_type
    import capo_sso.types.email_address_type


class AccountInfo(TypedDict, closed=True):
    account_id: NotRequired["capo_sso.types.account_id_type.AccountIdType"]
    """<p>The identifier of the AWS account that is assigned to the user.</p>"""
    account_name: NotRequired["capo_sso.types.account_name_type.AccountNameType"]
    """<p>The display name of the AWS account that is assigned to the user.</p>"""
    email_address: NotRequired["capo_sso.types.email_address_type.EmailAddressType"]
    """<p>The email address of the AWS account that is assigned to the user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountInfo:
    out: AccountInfo = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("accountName") is not None:
        out["account_name"] = data["accountName"]
    if data.get("emailAddress") is not None:
        out["email_address"] = data["emailAddress"]
    return out
