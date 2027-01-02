"""Generated from Smithy shape ``com.amazonaws.sso#ListAccountsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso.types.account_list_type
    import capo_sso.types.next_token_type


class ListAccountsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_sso.types.next_token_type.NextTokenType"]
    """<p>The page token client that is used to retrieve the list of accounts.</p>"""
    account_list: NotRequired["capo_sso.types.account_list_type.AccountListType"]
    """<p>A paginated response with the list of account information and the next token if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAccountsResponse:
    out: ListAccountsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("accountList") is not None:
        import capo_sso.types.account_list_type

        out["account_list"] = capo_sso.types.account_list_type._deserialize_json(
            data["accountList"]
        )
    return out
