"""Generated from Smithy shape ``com.amazonaws.rds#DataGroupRestoreConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds.types.data_group_restore_configuration

DataGroupRestoreConfigurationList: TypeAlias = list[
    "capo_rds.types.data_group_restore_configuration.DataGroupRestoreConfiguration"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: DataGroupRestoreConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.data_group_restore_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.data_group_restore_configuration._serialize_query(
            item, pairs, f"{prefix}.DataGroupRestoreConfiguration.{n}"
        )


def _serialize_query_flat(
    value: DataGroupRestoreConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.data_group_restore_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.data_group_restore_configuration._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
