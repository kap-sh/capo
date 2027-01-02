"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#DeleteRuleInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.rule_arn


class DeleteRuleInput(TypedDict, closed=True):
    rule_arn: NotRequired["capo_elastic_load_balancing_v2.types.rule_arn.RuleArn"]
    """<p>The Amazon Resource Name (ARN) of the rule.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteRuleInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "rule_arn" in value:
        pairs.append((f"{key_prefix}RuleArn", str(value["rule_arn"])))
