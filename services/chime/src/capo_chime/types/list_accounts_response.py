"""Generated from Smithy shape ``com.amazonaws.chime#ListAccountsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.account_list
    import capo_chime.types.string


class ListAccountsResponse(TypedDict, closed=True):
    accounts: NotRequired["capo_chime.types.account_list.AccountList"]
    """<p>List of Amazon Chime accounts and account details.</p>"""
    next_token: NotRequired["capo_chime.types.string.String"]
    """<p>The token to use to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAccountsResponse:
    out: ListAccountsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Accounts") is not None:
        import capo_chime.types.account_list

        out["accounts"] = capo_chime.types.account_list._deserialize_json(
            data["Accounts"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
