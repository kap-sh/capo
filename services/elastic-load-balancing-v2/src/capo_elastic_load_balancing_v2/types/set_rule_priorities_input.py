"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#SetRulePrioritiesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.rule_priority_list


class SetRulePrioritiesInput(TypedDict, closed=True):
    rule_priorities: NotRequired[
        "capo_elastic_load_balancing_v2.types.rule_priority_list.RulePriorityList"
    ]
    """<p>The rule priorities.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SetRulePrioritiesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "rule_priorities" in value:
        import capo_elastic_load_balancing_v2.types.rule_priority_list

        capo_elastic_load_balancing_v2.types.rule_priority_list._serialize_query(
            value["rule_priorities"], pairs, f"{key_prefix}RulePriorities"
        )
