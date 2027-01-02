"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ResourceArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.resource_arn

ResourceArns: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.resource_arn.ResourceArn"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ResourceArns, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: ResourceArns, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
