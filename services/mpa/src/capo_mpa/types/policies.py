"""Generated from Smithy shape ``com.amazonaws.mpa#Policies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mpa.types.policy

Policies: TypeAlias = list["capo_mpa.types.policy.Policy"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Policies:
    import capo_mpa.types.policy

    out: Policies = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mpa.types.policy._deserialize_json(item))
    return out
