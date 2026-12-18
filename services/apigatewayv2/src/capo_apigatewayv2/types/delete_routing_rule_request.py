"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#DeleteRoutingRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string


class DeleteRoutingRuleRequest(TypedDict, closed=True):
    domain_name: "capo_apigatewayv2.types.__string.__string"
    """<p>The domain name.</p>"""
    domain_name_id: NotRequired["capo_apigatewayv2.types.__string.__string"]
    """<p>The domain name ID.</p>"""
    routing_rule_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The routing rule ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteRoutingRuleRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteRoutingRuleRequest:
    out: DeleteRoutingRuleRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("DomainNameId") is not None:
        out["domain_name_id"] = data["DomainNameId"]
    if data.get("RoutingRuleId") is not None:
        out["routing_rule_id"] = data["RoutingRuleId"]
    else:
        out["routing_rule_id"] = ""
    return out
