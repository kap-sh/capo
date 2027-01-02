"""Generated from Smithy shape ``com.amazonaws.opensearch#AuthorizedPrincipalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.authorized_principal

AuthorizedPrincipalList: TypeAlias = list[
    "capo_opensearch.types.authorized_principal.AuthorizedPrincipal"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AuthorizedPrincipalList:
    import capo_opensearch.types.authorized_principal

    out: AuthorizedPrincipalList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.authorized_principal._deserialize_json(item))
    return out
