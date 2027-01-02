"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#__listOfRoutingRule``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apigatewayv2.types.routing_rule

__listOfRoutingRule: TypeAlias = list[
    "capo_apigatewayv2.types.routing_rule.RoutingRule"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfRoutingRule:
    import capo_apigatewayv2.types.routing_rule

    out: __listOfRoutingRule = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apigatewayv2.types.routing_rule._deserialize_json(item))
    return out
