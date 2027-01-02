"""Generated from Smithy shape ``com.amazonaws.appsync#ListResolversResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.pagination_token
    import capo_appsync.types.resolvers


class ListResolversResponse(TypedDict, closed=True):
    resolvers: NotRequired["capo_appsync.types.resolvers.Resolvers"]
    """<p>The <code>Resolver</code> objects.</p>"""
    next_token: NotRequired["capo_appsync.types.pagination_token.PaginationToken"]
    """<p>An identifier to pass in the next request to this operation to return the next set of items in the list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListResolversResponse:
    out: ListResolversResponse = {}  # type: ignore[typeddict-item]
    if data.get("resolvers") is not None:
        import capo_appsync.types.resolvers

        out["resolvers"] = capo_appsync.types.resolvers._deserialize_json(
            data["resolvers"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
