"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#RoutingRuleAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.routing_rule_action_invoke_api


class RoutingRuleAction(TypedDict, closed=True):
    invoke_api: NotRequired[
        "capo_apigatewayv2.types.routing_rule_action_invoke_api.RoutingRuleActionInvokeApi"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: RoutingRuleAction) -> dict:
    out: dict = {}
    if "invoke_api" in value:
        import capo_apigatewayv2.types.routing_rule_action_invoke_api

        out["invokeApi"] = (
            capo_apigatewayv2.types.routing_rule_action_invoke_api._serialize_json(
                value["invoke_api"]
            )
        )
    return out


def _deserialize_json(data: dict) -> RoutingRuleAction:
    out: RoutingRuleAction = {}  # type: ignore[typeddict-item]
    if data.get("invokeApi") is not None:
        import capo_apigatewayv2.types.routing_rule_action_invoke_api

        out["invoke_api"] = (
            capo_apigatewayv2.types.routing_rule_action_invoke_api._deserialize_json(
                data["invokeApi"]
            )
        )
    return out
