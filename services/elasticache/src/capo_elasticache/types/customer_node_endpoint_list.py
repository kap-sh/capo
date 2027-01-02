"""Generated from Smithy shape ``com.amazonaws.elasticache#CustomerNodeEndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticache.types.customer_node_endpoint

CustomerNodeEndpointList: TypeAlias = list[
    "capo_elasticache.types.customer_node_endpoint.CustomerNodeEndpoint"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: CustomerNodeEndpointList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.customer_node_endpoint

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.customer_node_endpoint._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: CustomerNodeEndpointList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.customer_node_endpoint

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.customer_node_endpoint._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
