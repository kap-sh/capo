"""Generated from Smithy shape ``com.amazonaws.iot#Policies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.policy

Policies: TypeAlias = list["capo_iot.types.policy.Policy"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Policies:
    import capo_iot.types.policy

    out: Policies = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.policy._deserialize_json(item))
    return out
