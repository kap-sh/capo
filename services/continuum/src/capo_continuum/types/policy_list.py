"""Generated from Smithy shape ``com.amazonaws.continuum#PolicyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.policy_list_entry

PolicyList: TypeAlias = list["capo_continuum.types.policy_list_entry.PolicyListEntry"]


# --- restJson1 ser/de ---
def serialize_json(value: PolicyList) -> list:
    import capo_continuum.types.policy_list_entry

    out: list = []
    for item in value:
        out.append(capo_continuum.types.policy_list_entry.serialize_json(item))
    return out


def deserialize_json(data: list) -> PolicyList:
    import capo_continuum.types.policy_list_entry

    out: PolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.policy_list_entry.deserialize_json(item))
    return out
