"""Generated from Smithy shape ``com.amazonaws.appsync#Resolvers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appsync.types.resolver

Resolvers: TypeAlias = list["capo_appsync.types.resolver.Resolver"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Resolvers:
    import capo_appsync.types.resolver

    out: Resolvers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appsync.types.resolver._deserialize_json(item))
    return out
