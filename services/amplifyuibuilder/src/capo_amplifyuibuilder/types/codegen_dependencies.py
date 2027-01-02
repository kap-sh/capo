"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CodegenDependencies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.codegen_dependency

CodegenDependencies: TypeAlias = list[
    "capo_amplifyuibuilder.types.codegen_dependency.CodegenDependency"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CodegenDependencies:
    import capo_amplifyuibuilder.types.codegen_dependency

    out: CodegenDependencies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifyuibuilder.types.codegen_dependency._deserialize_json(item)
        )
    return out
