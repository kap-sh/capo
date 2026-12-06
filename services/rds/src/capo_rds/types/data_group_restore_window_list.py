"""Generated from Smithy shape ``com.amazonaws.rds#DataGroupRestoreWindowList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.data_group_restore_window

DataGroupRestoreWindowList: TypeAlias = list[
    "capo_rds.types.data_group_restore_window.DataGroupRestoreWindow"
]


# --- awsQuery ser/de ---
def serialize_query(
    value: DataGroupRestoreWindowList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.data_group_restore_window

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.data_group_restore_window.serialize_query(
            item, pairs, f"{prefix}.DataGroupRestoreWindow.{n}"
        )


def deserialize_query(el: Element) -> DataGroupRestoreWindowList:
    import capo_rds.types.data_group_restore_window

    out: DataGroupRestoreWindowList = []
    for child in el.findall("DataGroupRestoreWindow"):
        out.append(capo_rds.types.data_group_restore_window.deserialize_query(child))
    return out


def serialize_query_flat(
    value: DataGroupRestoreWindowList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.data_group_restore_window

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.data_group_restore_window.serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_query_flat(parent: Element, tag: str) -> DataGroupRestoreWindowList:
    import capo_rds.types.data_group_restore_window

    out: DataGroupRestoreWindowList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.data_group_restore_window.deserialize_query(child))
    return out
