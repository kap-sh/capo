"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#GetRoutingRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__list_of_routing_rule_action
    import capo_apigatewayv2.types.__list_of_routing_rule_condition
    import capo_apigatewayv2.types.arn
    import capo_apigatewayv2.types.id
    import capo_apigatewayv2.types.routing_rule_priority


class GetRoutingRuleResponse(TypedDict, closed=True):
    actions: NotRequired[
        "capo_apigatewayv2.types.__list_of_routing_rule_action.__listOfRoutingRuleAction"
    ]
    """<p>The resulting action based on matching a routing rules condition. Only InvokeApi is supported.</p>"""
    conditions: NotRequired[
        "capo_apigatewayv2.types.__list_of_routing_rule_condition.__listOfRoutingRuleCondition"
    ]
    """<p>The conditions of the routing rule.</p>"""
    priority: NotRequired[
        "capo_apigatewayv2.types.routing_rule_priority.RoutingRulePriority"
    ]
    """<p>The order in which API Gateway evaluates a rule. Priority is evaluated from the lowest value to the highest value.</p>"""
    routing_rule_arn: NotRequired["capo_apigatewayv2.types.arn.Arn"]
    """<p>The routing rule ARN.</p>"""
    routing_rule_id: NotRequired["capo_apigatewayv2.types.id.Id"]
    """<p>The routing rule ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRoutingRuleResponse:
    out: GetRoutingRuleResponse = {}  # type: ignore[typeddict-item]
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
