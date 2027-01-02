"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#PolicyAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.policy_attribute

PolicyAttributes: TypeAlias = list[
    "capo_elastic_load_balancing.types.policy_attribute.PolicyAttribute"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: PolicyAttributes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing.types.policy_attribute

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing.types.policy_attribute._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: PolicyAttributes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing.types.policy_attribute

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing.types.policy_attribute._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
