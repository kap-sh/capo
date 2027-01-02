"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#__listOfRoutingRuleAction``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apigatewayv2.types.routing_rule_action

__listOfRoutingRuleAction: TypeAlias = list[
    "capo_apigatewayv2.types.routing_rule_action.RoutingRuleAction"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfRoutingRuleAction) -> list:
    import capo_apigatewayv2.types.routing_rule_action

    out: list = []
    for item in value:
        out.append(capo_apigatewayv2.types.routing_rule_action._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfRoutingRuleAction:
    import capo_apigatewayv2.types.routing_rule_action

    out: __listOfRoutingRuleAction = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apigatewayv2.types.routing_rule_action._deserialize_json(item))
    return out
