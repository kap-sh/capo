"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#LoadBalancerNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.access_point_name

LoadBalancerNames: TypeAlias = list[
    "capo_elastic_load_balancing.types.access_point_name.AccessPointName"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: LoadBalancerNames, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: LoadBalancerNames, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
