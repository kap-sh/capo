"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ScopeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.scope_type

ScopeList: TypeAlias = list["capo_credentialbroker_control.types.scope_type.ScopeType"]


# --- restJson1 ser/de ---
def _serialize_json(value: ScopeList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ScopeList:
    return [item for item in data if item is not None]
