"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#CodeSnippet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_security.types.code_line

CodeSnippet: TypeAlias = list["capo_codeguru_security.types.code_line.CodeLine"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CodeSnippet:
    import capo_codeguru_security.types.code_line

    out: CodeSnippet = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeguru_security.types.code_line._deserialize_json(item))
    return out
