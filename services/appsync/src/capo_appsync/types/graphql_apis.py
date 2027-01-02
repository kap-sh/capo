"""Generated from Smithy shape ``com.amazonaws.appsync#GraphqlApis``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appsync.types.graphql_api

GraphqlApis: TypeAlias = list["capo_appsync.types.graphql_api.GraphqlApi"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GraphqlApis:
    import capo_appsync.types.graphql_api

    out: GraphqlApis = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appsync.types.graphql_api._deserialize_json(item))
    return out
