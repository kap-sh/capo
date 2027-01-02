"""Generated from Smithy shape ``com.amazonaws.securityhub#CreateMembersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.account_details_list


class CreateMembersRequest(TypedDict, closed=True):
    account_details: NotRequired[
        "capo_securityhub.types.account_details_list.AccountDetailsList"
    ]
    """<p>The list of accounts to associate with the Security Hub CSPM administrator account. For each account, the list includes the account ID and optionally the email address.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateMembersRequest) -> dict:
    out: dict = {}
    if "account_details" in value:
        import capo_securityhub.types.account_details_list

        out["AccountDetails"] = (
            capo_securityhub.types.account_details_list._serialize_json(
                value["account_details"]
            )
        )
    return out
