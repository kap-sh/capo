"""Generated from Smithy shape ``com.amazonaws.macie2#ListMembersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_member
    import capo_macie2.types.__string


class ListMembersResponse(TypedDict, closed=True):
    members: NotRequired["capo_macie2.types.__list_of_member.__listOfMember"]
    """<p>An array of objects, one for each account that's associated with the administrator account and matches the criteria specified in the request.</p>"""
    next_token: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMembersResponse:
    out: ListMembersResponse = {}  # type: ignore[typeddict-item]
    if data.get("members") is not None:
        import capo_macie2.types.__list_of_member

        out["members"] = capo_macie2.types.__list_of_member._deserialize_json(
            data["members"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
