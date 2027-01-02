"""Generated from Smithy shape ``com.amazonaws.freetier#Expressions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_freetier.types.expression

Expressions: TypeAlias = list["capo_freetier.types.expression.Expression"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Expressions) -> list:
    import capo_freetier.types.expression

    out: list = []
    for item in value:
        out.append(capo_freetier.types.expression._serialize_aws_json_1_0(item))
    return out
