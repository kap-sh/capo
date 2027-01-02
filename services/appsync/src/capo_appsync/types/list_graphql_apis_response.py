"""Generated from Smithy shape ``com.amazonaws.appsync#ListGraphqlApisResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.graphql_apis
    import capo_appsync.types.pagination_token


class ListGraphqlApisResponse(TypedDict, closed=True):
    graphql_apis: NotRequired["capo_appsync.types.graphql_apis.GraphqlApis"]
    """<p>The <code>GraphqlApi</code> objects.</p>"""
    next_token: NotRequired["capo_appsync.types.pagination_token.PaginationToken"]
    """<p>An identifier to pass in the next request to this operation to return the next set of items in the list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListGraphqlApisResponse:
    out: ListGraphqlApisResponse = {}  # type: ignore[typeddict-item]
    if data.get("graphqlApis") is not None:
        import capo_appsync.types.graphql_apis

        out["graphql_apis"] = capo_appsync.types.graphql_apis._deserialize_json(
            data["graphqlApis"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
