"""Generated from Smithy shape ``com.amazonaws.glacier#AccessControlPolicyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glacier.types.grant

AccessControlPolicyList: TypeAlias = list["capo_glacier.types.grant.Grant"]


# --- restJson1 ser/de ---
def _serialize_json(value: AccessControlPolicyList) -> list:
    import capo_glacier.types.grant

    out: list = []
    for item in value:
        out.append(capo_glacier.types.grant._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AccessControlPolicyList:
    import capo_glacier.types.grant

    out: AccessControlPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glacier.types.grant._deserialize_json(item))
    return out
