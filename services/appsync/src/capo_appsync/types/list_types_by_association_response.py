"""Generated from Smithy shape ``com.amazonaws.appsync#ListTypesByAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.pagination_token
    import capo_appsync.types.type_list


class ListTypesByAssociationResponse(TypedDict, closed=True):
    types: NotRequired["capo_appsync.types.type_list.TypeList"]
    """<p>The <code>Type</code> objects.</p>"""
    next_token: NotRequired["capo_appsync.types.pagination_token.PaginationToken"]
    """<p>An identifier that was returned from the previous call to this operation, which you can use to return the next set of items in the list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTypesByAssociationResponse:
    out: ListTypesByAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("types") is not None:
        import capo_appsync.types.type_list

        out["types"] = capo_appsync.types.type_list._deserialize_json(data["types"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
