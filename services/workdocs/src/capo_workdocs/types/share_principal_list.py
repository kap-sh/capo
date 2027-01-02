"""Generated from Smithy shape ``com.amazonaws.workdocs#SharePrincipalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workdocs.types.share_principal

SharePrincipalList: TypeAlias = list[
    "capo_workdocs.types.share_principal.SharePrincipal"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SharePrincipalList) -> list:
    import capo_workdocs.types.share_principal

    out: list = []
    for item in value:
        out.append(capo_workdocs.types.share_principal._serialize_json(item))
    return out
