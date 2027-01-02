"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#RulePriorityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.rule_priority_pair

RulePriorityList: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.rule_priority_pair.RulePriorityPair"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: RulePriorityList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing_v2.types.rule_priority_pair

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing_v2.types.rule_priority_pair._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: RulePriorityList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing_v2.types.rule_priority_pair

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing_v2.types.rule_priority_pair._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
