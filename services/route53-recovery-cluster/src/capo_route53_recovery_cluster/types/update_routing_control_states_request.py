"""Generated from Smithy shape ``com.amazonaws.route53recoverycluster#UpdateRoutingControlStatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_cluster.types.arns
    import capo_route53_recovery_cluster.types.update_routing_control_state_entries


class UpdateRoutingControlStatesRequest(TypedDict, closed=True):
    update_routing_control_state_entries: "capo_route53_recovery_cluster.types.update_routing_control_state_entries.UpdateRoutingControlStateEntries"
    """<p>A set of routing control entries that you want to update.</p>"""
    safety_rules_to_override: NotRequired[
        "capo_route53_recovery_cluster.types.arns.Arns"
    ]
    """<p>The Amazon Resource Names (ARNs) for the safety rules that you want to override when you're updating routing control states. You can override one safety rule or multiple safety rules by including one or more ARNs, separated by commas.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.override-safety-rule.html"> Override safety rules to reroute traffic</a> in the Amazon Route 53 Application Recovery Controller Developer Guide.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateRoutingControlStatesRequest) -> dict:
    out: dict = {}
    import capo_route53_recovery_cluster.types.update_routing_control_state_entries

    out["UpdateRoutingControlStateEntries"] = (
        capo_route53_recovery_cluster.types.update_routing_control_state_entries._serialize_aws_json_1_0(
            value["update_routing_control_state_entries"]
        )
    )
    if "safety_rules_to_override" in value:
        import capo_route53_recovery_cluster.types.arns

        out["SafetyRulesToOverride"] = (
            capo_route53_recovery_cluster.types.arns._serialize_aws_json_1_0(
                value["safety_rules_to_override"]
            )
        )
    return out
