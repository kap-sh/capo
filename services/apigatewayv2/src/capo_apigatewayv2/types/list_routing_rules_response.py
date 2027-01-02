"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#ListRoutingRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__list_of_routing_rule
    import capo_apigatewayv2.types.next_token


class ListRoutingRulesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_apigatewayv2.types.next_token.NextToken"]
    routing_rules: NotRequired[
        "capo_apigatewayv2.types.__list_of_routing_rule.__listOfRoutingRule"
    ]
    """<p>The routing rules.<p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRoutingRulesResponse:
    out: ListRoutingRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("routingRules") is not None:
        import capo_apigatewayv2.types.__list_of_routing_rule

        out["routing_rules"] = (
            capo_apigatewayv2.types.__list_of_routing_rule._deserialize_json(
                data["routingRules"]
            )
        )
    return out
