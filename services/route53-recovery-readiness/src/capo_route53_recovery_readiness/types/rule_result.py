"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#RuleResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__list_of_message
    import capo_route53_recovery_readiness.types.__string
    import capo_route53_recovery_readiness.types.readiness
    import capo_route53_recovery_readiness.types.readiness_check_timestamp


class RuleResult(TypedDict, closed=True):
    last_checked_timestamp: NotRequired[
        "capo_route53_recovery_readiness.types.readiness_check_timestamp.ReadinessCheckTimestamp"
    ]
    """<p>The time the resource was last checked for readiness, in ISO-8601 format, UTC.</p>"""
    messages: NotRequired[
        "capo_route53_recovery_readiness.types.__list_of_message.__listOfMessage"
    ]
    """<p>Details about the resource's readiness.</p>"""
    readiness: NotRequired["capo_route53_recovery_readiness.types.readiness.Readiness"]
    """<p>The readiness at rule level.</p>"""
    rule_id: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The identifier of the rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RuleResult:
    out: RuleResult = {}  # type: ignore[typeddict-item]
    if data.get("lastCheckedTimestamp") is not None:
        import capo_route53_recovery_readiness.types.readiness_check_timestamp

        out["last_checked_timestamp"] = (
            capo_route53_recovery_readiness.types.readiness_check_timestamp._deserialize_json(
                data["lastCheckedTimestamp"]
            )
        )
    if data.get("messages") is not None:
        import capo_route53_recovery_readiness.types.__list_of_message

        out["messages"] = (
            capo_route53_recovery_readiness.types.__list_of_message._deserialize_json(
                data["messages"]
            )
        )
    if data.get("readiness") is not None:
        import capo_route53_recovery_readiness.types.readiness

        out["readiness"] = (
            capo_route53_recovery_readiness.types.readiness._deserialize_json(
                data["readiness"]
            )
        )
    if data.get("ruleId") is not None:
        out["rule_id"] = data["ruleId"]
    return out
