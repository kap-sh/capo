"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#TargetDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.target_description

TargetDescriptions: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.target_description.TargetDescription"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: TargetDescriptions, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing_v2.types.target_description

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing_v2.types.target_description._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: TargetDescriptions, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing_v2.types.target_description

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing_v2.types.target_description._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
