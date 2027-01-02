"""Generated from Smithy shape ``com.amazonaws.drs#ListStagingAccountsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.accounts
    import capo_drs.types.pagination_token


class ListStagingAccountsResponse(TypedDict, closed=True):
    accounts: NotRequired["capo_drs.types.accounts.Accounts"]
    """<p>An array of staging AWS Accounts.</p>"""
    next_token: NotRequired["capo_drs.types.pagination_token.PaginationToken"]
    """<p>The token of the next staging Account to retrieve.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListStagingAccountsResponse:
    out: ListStagingAccountsResponse = {}  # type: ignore[typeddict-item]
    if data.get("accounts") is not None:
        import capo_drs.types.accounts

        out["accounts"] = capo_drs.types.accounts._deserialize_json(data["accounts"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
