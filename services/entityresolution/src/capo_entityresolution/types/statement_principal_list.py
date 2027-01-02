"""Generated from Smithy shape ``com.amazonaws.entityresolution#StatementPrincipalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.statement_principal

StatementPrincipalList: TypeAlias = list[
    "capo_entityresolution.types.statement_principal.StatementPrincipal"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StatementPrincipalList) -> list:
    return list(value)
