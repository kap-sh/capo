"""Generated from Smithy shape ``com.amazonaws.mpa#PoliciesReferences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mpa.types.policy_reference

PoliciesReferences: TypeAlias = list["capo_mpa.types.policy_reference.PolicyReference"]


# --- restJson1 ser/de ---
def _serialize_json(value: PoliciesReferences) -> list:
    import capo_mpa.types.policy_reference

    out: list = []
    for item in value:
        out.append(capo_mpa.types.policy_reference._serialize_json(item))
    return out


def _deserialize_json(data: list) -> PoliciesReferences:
    import capo_mpa.types.policy_reference

    out: PoliciesReferences = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mpa.types.policy_reference._deserialize_json(item))
    return out
