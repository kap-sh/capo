"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#RepositoryAssociationStates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.repository_association_state

RepositoryAssociationStates: TypeAlias = list[
    "capo_codeguru_reviewer.types.repository_association_state.RepositoryAssociationState"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RepositoryAssociationStates) -> list:
    import capo_codeguru_reviewer.types.repository_association_state

    out: list = []
    for item in value:
        out.append(
            capo_codeguru_reviewer.types.repository_association_state._serialize_json(
                item
            )
        )
    return out
