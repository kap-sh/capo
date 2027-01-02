"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#RulePriorityPair``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.rule_arn
    import capo_elastic_load_balancing_v2.types.rule_priority


class RulePriorityPair(TypedDict, closed=True):
    rule_arn: NotRequired["capo_elastic_load_balancing_v2.types.rule_arn.RuleArn"]
    """<p>The Amazon Resource Name (ARN) of the rule.</p>"""
    priority: NotRequired[
        "capo_elastic_load_balancing_v2.types.rule_priority.RulePriority"
    ]
    """<p>The rule priority.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RulePriorityPair, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "rule_arn" in value:
        pairs.append((f"{key_prefix}RuleArn", str(value["rule_arn"])))
    if "priority" in value:
        pairs.append((f"{key_prefix}Priority", str(value["priority"])))
