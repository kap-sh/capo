"""Generated from Smithy shape ``com.amazonaws.elasticache#RegionalConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticache.types.regional_configuration

RegionalConfigurationList: TypeAlias = list[
    "capo_elasticache.types.regional_configuration.RegionalConfiguration"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: RegionalConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.regional_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.regional_configuration._serialize_query(
            item, pairs, f"{prefix}.RegionalConfiguration.{n}"
        )


def _serialize_query_flat(
    value: RegionalConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.regional_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.regional_configuration._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
