"""Generated from Smithy shape ``com.amazonaws.rds#DataGroupRestoreConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.data_group_restore_configuration

DataGroupRestoreConfigurationList: TypeAlias = list[
    "capo_rds.types.data_group_restore_configuration.DataGroupRestoreConfiguration"
]


# --- awsQuery ser/de ---
def serialize_query(
    value: DataGroupRestoreConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.data_group_restore_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.data_group_restore_configuration.serialize_query(
            item, pairs, f"{prefix}.DataGroupRestoreConfiguration.{n}"
        )


def deserialize_query(el: Element) -> DataGroupRestoreConfigurationList:
    import capo_rds.types.data_group_restore_configuration

    out: DataGroupRestoreConfigurationList = []
    for child in el.findall("DataGroupRestoreConfiguration"):
        out.append(
            capo_rds.types.data_group_restore_configuration.deserialize_query(child)
        )
    return out


def serialize_query_flat(
    value: DataGroupRestoreConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.data_group_restore_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.data_group_restore_configuration.serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_query_flat(
    parent: Element, tag: str
) -> DataGroupRestoreConfigurationList:
    import capo_rds.types.data_group_restore_configuration

    out: DataGroupRestoreConfigurationList = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.data_group_restore_configuration.deserialize_query(child)
        )
    return out
