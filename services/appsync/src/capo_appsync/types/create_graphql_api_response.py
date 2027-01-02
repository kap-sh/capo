"""Generated from Smithy shape ``com.amazonaws.appsync#CreateGraphqlApiResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.graphql_api


class CreateGraphqlApiResponse(TypedDict, closed=True):
    graphql_api: NotRequired["capo_appsync.types.graphql_api.GraphqlApi"]
    """<p>The <code>GraphqlApi</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateGraphqlApiResponse:
    out: CreateGraphqlApiResponse = {}  # type: ignore[typeddict-item]
    if data.get("graphqlApi") is not None:
        import capo_appsync.types.graphql_api

        out["graphql_api"] = capo_appsync.types.graphql_api._deserialize_json(
            data["graphqlApi"]
        )
    return out
