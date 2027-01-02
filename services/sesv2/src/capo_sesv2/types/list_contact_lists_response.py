"""Generated from Smithy shape ``com.amazonaws.sesv2#ListContactListsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.list_of_contact_lists
    import capo_sesv2.types.next_token


class ListContactListsResponse(TypedDict, closed=True):
    contact_lists: NotRequired[
        "capo_sesv2.types.list_of_contact_lists.ListOfContactLists"
    ]
    """<p>The available contact lists.</p>"""
    next_token: NotRequired["capo_sesv2.types.next_token.NextToken"]
    """<p>A string token indicating that there might be additional contact lists available to be listed. Copy this token to a subsequent call to <code>ListContactLists</code> with the same parameters to retrieve the next page of contact lists.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListContactListsResponse:
    out: ListContactListsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactLists") is not None:
        import capo_sesv2.types.list_of_contact_lists

        out["contact_lists"] = capo_sesv2.types.list_of_contact_lists._deserialize_json(
            data["ContactLists"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
