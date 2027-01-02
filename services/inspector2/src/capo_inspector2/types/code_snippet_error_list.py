"""Generated from Smithy shape ``com.amazonaws.inspector2#CodeSnippetErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.code_snippet_error

CodeSnippetErrorList: TypeAlias = list[
    "capo_inspector2.types.code_snippet_error.CodeSnippetError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CodeSnippetErrorList:
    import capo_inspector2.types.code_snippet_error

    out: CodeSnippetErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.code_snippet_error._deserialize_json(item))
    return out
