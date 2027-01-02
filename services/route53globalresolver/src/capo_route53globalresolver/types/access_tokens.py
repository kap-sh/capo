"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#AccessTokens``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53globalresolver.types.access_token_item

AccessTokens: TypeAlias = list[
    "capo_route53globalresolver.types.access_token_item.AccessTokenItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccessTokens:
    import capo_route53globalresolver.types.access_token_item

    out: AccessTokens = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53globalresolver.types.access_token_item._deserialize_json(item)
        )
    return out
