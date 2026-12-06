"""Generated from Smithy shape ``com.amazonaws.networkmanager#PrincipalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.principal

PrincipalList: TypeAlias = list["capo_networkmanager.types.principal.Principal"]


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalList) -> list:
    return list(value)


def deserialize_json(data: list) -> PrincipalList:
    return [item for item in data if item is not None]
