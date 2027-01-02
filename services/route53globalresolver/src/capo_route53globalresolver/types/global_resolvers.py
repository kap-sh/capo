"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#GlobalResolvers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53globalresolver.types.global_resolvers_item

GlobalResolvers: TypeAlias = list[
    "capo_route53globalresolver.types.global_resolvers_item.GlobalResolversItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GlobalResolvers:
    import capo_route53globalresolver.types.global_resolvers_item

    out: GlobalResolvers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53globalresolver.types.global_resolvers_item._deserialize_json(
                item
            )
        )
    return out
