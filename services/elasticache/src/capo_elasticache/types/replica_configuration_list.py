"""Generated from Smithy shape ``com.amazonaws.elasticache#ReplicaConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticache.types.configure_shard

ReplicaConfigurationList: TypeAlias = list[
    "capo_elasticache.types.configure_shard.ConfigureShard"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ReplicaConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.configure_shard

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.configure_shard._serialize_query(
            item, pairs, f"{prefix}.ConfigureShard.{n}"
        )


def _serialize_query_flat(
    value: ReplicaConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.configure_shard

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.configure_shard._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
