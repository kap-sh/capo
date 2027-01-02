"""Generated from Smithy shape ``com.amazonaws.detective#ListOrganizationAdminAccountsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.administrator_list
    import capo_detective.types.pagination_token


class ListOrganizationAdminAccountsResponse(TypedDict, closed=True):
    administrators: NotRequired[
        "capo_detective.types.administrator_list.AdministratorList"
    ]
    """<p>The list of Detective administrator accounts.</p>"""
    next_token: NotRequired["capo_detective.types.pagination_token.PaginationToken"]
    """<p>If there are more accounts remaining in the results, then this is the pagination token to use to request the next page of accounts.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListOrganizationAdminAccountsResponse:
    out: ListOrganizationAdminAccountsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Administrators") is not None:
        import capo_detective.types.administrator_list

        out["administrators"] = (
            capo_detective.types.administrator_list._deserialize_json(
                data["Administrators"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
