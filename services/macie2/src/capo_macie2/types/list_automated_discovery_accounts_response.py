"""Generated from Smithy shape ``com.amazonaws.macie2#ListAutomatedDiscoveryAccountsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_automated_discovery_account
    import capo_macie2.types.__string


class ListAutomatedDiscoveryAccountsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_macie2.types.__list_of_automated_discovery_account.__listOfAutomatedDiscoveryAccount"
    ]
    """<p>An array of objects, one for each account specified in the request. Each object specifies the Amazon Web Services account ID for an account and the current status of automated sensitive data discovery for that account.</p>"""
    next_token: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAutomatedDiscoveryAccountsResponse:
    out: ListAutomatedDiscoveryAccountsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_macie2.types.__list_of_automated_discovery_account

        out["items"] = (
            capo_macie2.types.__list_of_automated_discovery_account._deserialize_json(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
