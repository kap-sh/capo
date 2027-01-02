"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ExpressionVariables``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.expression_variable

ExpressionVariables: TypeAlias = list[
    "capo_iotsitewise.types.expression_variable.ExpressionVariable"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExpressionVariables) -> list:
    import capo_iotsitewise.types.expression_variable

    out: list = []
    for item in value:
        out.append(capo_iotsitewise.types.expression_variable._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ExpressionVariables:
    import capo_iotsitewise.types.expression_variable

    out: ExpressionVariables = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.expression_variable._deserialize_json(item))
    return out
