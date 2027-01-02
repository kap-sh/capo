"""Generated from Smithy shape ``com.amazonaws.elasticache#NodeGroupConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticache.types.node_group_configuration

NodeGroupConfigurationList: TypeAlias = list[
    "capo_elasticache.types.node_group_configuration.NodeGroupConfiguration"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: NodeGroupConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.node_group_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.node_group_configuration._serialize_query(
            item, pairs, f"{prefix}.NodeGroupConfiguration.{n}"
        )


def _serialize_query_flat(
    value: NodeGroupConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.node_group_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.node_group_configuration._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
