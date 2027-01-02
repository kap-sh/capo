"""Generated from Smithy shape ``com.amazonaws.lakeformation#ScopeTargets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.scope_target

ScopeTargets: TypeAlias = list["capo_lakeformation.types.scope_target.ScopeTarget"]


# --- restJson1 ser/de ---
def _serialize_json(value: ScopeTargets) -> list:
    return list(value)


def _deserialize_json(data: list) -> ScopeTargets:
    return [item for item in data if item is not None]
