"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#CreateRoutingRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__list_of_routing_rule_action
    import capo_apigatewayv2.types.__list_of_routing_rule_condition
    import capo_apigatewayv2.types.arn
    import capo_apigatewayv2.types.id
    import capo_apigatewayv2.types.routing_rule_priority


class CreateRoutingRuleResponse(TypedDict, closed=True):
    actions: NotRequired[
        "capo_apigatewayv2.types.__list_of_routing_rule_action.__listOfRoutingRuleAction"
    ]
    """<p>Represents a routing rule action. The only supported action is invokeApi.</p>"""
    conditions: NotRequired[
        "capo_apigatewayv2.types.__list_of_routing_rule_condition.__listOfRoutingRuleCondition"
    ]
    """<p>Represents a condition. Conditions can contain up to two matchHeaders conditions and one matchBasePaths conditions. API Gateway evaluates header conditions and base path conditions together. You can only use AND between header and base path conditions.</p>"""
    priority: NotRequired[
        "capo_apigatewayv2.types.routing_rule_priority.RoutingRulePriority"
    ]
    """<p>Represents the priority of the routing rule.<p>"""
    routing_rule_arn: NotRequired["capo_apigatewayv2.types.arn.Arn"]
    """<p>The ARN of the domain name.<p>"""
    routing_rule_id: NotRequired["capo_apigatewayv2.types.id.Id"]
    """<p>The routing rule ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRoutingRuleResponse:
    out: CreateRoutingRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("actions") is not None:
        import capo_apigatewayv2.types.__list_of_routing_rule_action

        out["actions"] = (
            capo_apigatewayv2.types.__list_of_routing_rule_action._deserialize_json(
                data["actions"]
            )
        )
    if data.get("conditions") is not None:
        import capo_apigatewayv2.types.__list_of_routing_rule_condition

        out["conditions"] = (
            capo_apigatewayv2.types.__list_of_routing_rule_condition._deserialize_json(
                data["conditions"]
            )
        )
    if data.get("priority") is not None:
        out["priority"] = data["priority"]
    if data.get("routingRuleArn") is not None:
        out["routing_rule_arn"] = data["routingRuleArn"]
    if data.get("routingRuleId") is not None:
        out["routing_rule_id"] = data["routingRuleId"]
    return out
