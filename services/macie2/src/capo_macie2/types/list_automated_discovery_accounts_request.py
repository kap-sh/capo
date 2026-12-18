"""Generated from Smithy shape ``com.amazonaws.macie2#ListAutomatedDiscoveryAccountsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of__string
    import capo_macie2.types.__string
    import capo_macie2.types.max_results


class ListAutomatedDiscoveryAccountsRequest(TypedDict, closed=True):
    account_ids: NotRequired["capo_macie2.types.__list_of__string.__listOf__string"]
    """<p>The Amazon Web Services account ID for each account, for as many as 50 accounts. To retrieve the status for multiple accounts, append the accountIds parameter and argument for each account, separated by an ampersand (&amp;). To retrieve the status for all the accounts in an organization, omit this parameter.</p>"""
    max_results: NotRequired["capo_macie2.types.max_results.MaxResults"]
    """<p>The maximum number of items to include in each page of a paginated response.</p>"""
    next_token: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The nextToken string that specifies which page of results to return in a paginated response.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAutomatedDiscoveryAccountsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAutomatedDiscoveryAccountsRequest:
    out: ListAutomatedDiscoveryAccountsRequest = {}  # type: ignore[typeddict-item]
    if data.get("accountIds") is not None:
        import capo_macie2.types.__list_of__string

        out["account_ids"] = capo_macie2.types.__list_of__string.deserialize_json(
            data["accountIds"]
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
