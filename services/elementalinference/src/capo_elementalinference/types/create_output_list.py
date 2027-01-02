"""Generated from Smithy shape ``com.amazonaws.elementalinference#CreateOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elementalinference.types.create_output

CreateOutputList: TypeAlias = list[
    "capo_elementalinference.types.create_output.CreateOutput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateOutputList) -> list:
    import capo_elementalinference.types.create_output

    out: list = []
    for item in value:
        out.append(capo_elementalinference.types.create_output._serialize_json(item))
    return out
