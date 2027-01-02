"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#AccessSources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53globalresolver.types.access_sources_item

AccessSources: TypeAlias = list[
    "capo_route53globalresolver.types.access_sources_item.AccessSourcesItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccessSources:
    import capo_route53globalresolver.types.access_sources_item

    out: AccessSources = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53globalresolver.types.access_sources_item._deserialize_json(item)
        )
    return out
