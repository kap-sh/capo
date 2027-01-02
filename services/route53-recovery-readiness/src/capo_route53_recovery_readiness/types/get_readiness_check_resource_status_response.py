"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#GetReadinessCheckResourceStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__list_of_rule_result
    import capo_route53_recovery_readiness.types.__string
    import capo_route53_recovery_readiness.types.readiness


class GetReadinessCheckResourceStatusResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The token that identifies which batch of results you want to see.</p>"""
    readiness: NotRequired["capo_route53_recovery_readiness.types.readiness.Readiness"]
    """<p>The readiness at a rule level.</p>"""
    rules: NotRequired[
        "capo_route53_recovery_readiness.types.__list_of_rule_result.__listOfRuleResult"
    ]
    """<p>Details of the rule's results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetReadinessCheckResourceStatusResponse:
    out: GetReadinessCheckResourceStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("readiness") is not None:
        import capo_route53_recovery_readiness.types.readiness

        out["readiness"] = (
            capo_route53_recovery_readiness.types.readiness._deserialize_json(
                data["readiness"]
            )
        )
    if data.get("rules") is not None:
        import capo_route53_recovery_readiness.types.__list_of_rule_result

        out["rules"] = (
            capo_route53_recovery_readiness.types.__list_of_rule_result._deserialize_json(
                data["rules"]
            )
        )
    return out
