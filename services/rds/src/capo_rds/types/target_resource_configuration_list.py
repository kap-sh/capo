"""Generated from Smithy shape ``com.amazonaws.rds#TargetResourceConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds.types.target_resource_configuration

TargetResourceConfigurationList: TypeAlias = list[
    "capo_rds.types.target_resource_configuration.TargetResourceConfiguration"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: TargetResourceConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.target_resource_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.target_resource_configuration._serialize_query(
            item, pairs, f"{prefix}.TargetResourceConfiguration.{n}"
        )


def _serialize_query_flat(
    value: TargetResourceConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.target_resource_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.target_resource_configuration._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
