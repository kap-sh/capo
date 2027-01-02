"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#SubnetMappings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.subnet_mapping

SubnetMappings: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.subnet_mapping.SubnetMapping"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: SubnetMappings, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing_v2.types.subnet_mapping

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing_v2.types.subnet_mapping._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: SubnetMappings, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing_v2.types.subnet_mapping

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing_v2.types.subnet_mapping._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
