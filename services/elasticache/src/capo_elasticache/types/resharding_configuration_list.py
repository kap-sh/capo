"""Generated from Smithy shape ``com.amazonaws.elasticache#ReshardingConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticache.types.resharding_configuration

ReshardingConfigurationList: TypeAlias = list[
    "capo_elasticache.types.resharding_configuration.ReshardingConfiguration"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ReshardingConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.resharding_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.resharding_configuration._serialize_query(
            item, pairs, f"{prefix}.ReshardingConfiguration.{n}"
        )


def _serialize_query_flat(
    value: ReshardingConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.resharding_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.resharding_configuration._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
