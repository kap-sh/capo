"""Generated from Smithy shape ``com.amazonaws.mpa#IdentitySources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mpa.types.identity_source_for_list

IdentitySources: TypeAlias = list[
    "capo_mpa.types.identity_source_for_list.IdentitySourceForList"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IdentitySources:
    import capo_mpa.types.identity_source_for_list

    out: IdentitySources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mpa.types.identity_source_for_list._deserialize_json(item))
    return out
