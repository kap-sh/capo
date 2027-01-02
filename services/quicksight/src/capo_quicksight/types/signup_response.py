"""Generated from Smithy shape ``com.amazonaws.quicksight#SignupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.boolean
    import capo_quicksight.types.string


class SignupResponse(TypedDict, closed=True):
    iam_user: "capo_quicksight.types.boolean.Boolean"
    """<p>A Boolean that is <code>TRUE</code> if the Amazon Quick Sight uses IAM as an authentication method.</p>"""
    user_login_name: NotRequired["capo_quicksight.types.string.String"]
    """<p>The user login name for your Amazon Quick Sight account.</p>"""
    account_name: NotRequired["capo_quicksight.types.string.String"]
    """<p>The name of your Quick Sight account.</p>"""
    directory_type: NotRequired["capo_quicksight.types.string.String"]
    """<p>The type of Active Directory that is being used to authenticate the Amazon Quick Sight account. Valid values are <code>SIMPLE_AD</code>, <code>AD_CONNECTOR</code>, and <code>MICROSOFT_AD</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SignupResponse:
    out: SignupResponse = {}  # type: ignore[typeddict-item]
    if data.get("IAMUser") is not None:
        out["iam_user"] = data["IAMUser"]
    else:
        out["iam_user"] = False
    if data.get("userLoginName") is not None:
        out["user_login_name"] = data["userLoginName"]
    if data.get("accountName") is not None:
        out["account_name"] = data["accountName"]
    if data.get("directoryType") is not None:
        out["directory_type"] = data["directoryType"]
    return out
