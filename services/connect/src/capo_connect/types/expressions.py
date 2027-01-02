"""Generated from Smithy shape ``com.amazonaws.connect#Expressions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.expression

Expressions: TypeAlias = list["capo_connect.types.expression.Expression"]


# --- restJson1 ser/de ---
def _serialize_json(value: Expressions) -> list:
    import capo_connect.types.expression

    out: list = []
    for item in value:
        out.append(capo_connect.types.expression._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Expressions:
    import capo_connect.types.expression

    out: Expressions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.expression._deserialize_json(item))
    return out
