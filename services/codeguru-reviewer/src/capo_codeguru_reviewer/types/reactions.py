"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#Reactions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.reaction

Reactions: TypeAlias = list["capo_codeguru_reviewer.types.reaction.Reaction"]


# --- restJson1 ser/de ---
def _serialize_json(value: Reactions) -> list:
    import capo_codeguru_reviewer.types.reaction

    out: list = []
    for item in value:
        out.append(capo_codeguru_reviewer.types.reaction._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Reactions:
    import capo_codeguru_reviewer.types.reaction

    out: Reactions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeguru_reviewer.types.reaction._deserialize_json(item))
    return out
