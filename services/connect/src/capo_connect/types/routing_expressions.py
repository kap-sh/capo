"""Generated from Smithy shape ``com.amazonaws.connect#RoutingExpressions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.routing_expression

RoutingExpressions: TypeAlias = list[
    "capo_connect.types.routing_expression.RoutingExpression"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RoutingExpressions) -> list:
    return list(value)
