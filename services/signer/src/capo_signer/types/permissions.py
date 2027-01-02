"""Generated from Smithy shape ``com.amazonaws.signer#Permissions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signer.types.permission

Permissions: TypeAlias = list["capo_signer.types.permission.Permission"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Permissions:
    import capo_signer.types.permission

    out: Permissions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_signer.types.permission._deserialize_json(item))
    return out
