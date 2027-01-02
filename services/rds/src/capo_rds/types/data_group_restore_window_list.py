"""Generated from Smithy shape ``com.amazonaws.rds#DataGroupRestoreWindowList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.data_group_restore_window

DataGroupRestoreWindowList: TypeAlias = list[
    "capo_rds.types.data_group_restore_window.DataGroupRestoreWindow"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DataGroupRestoreWindowList:
    import capo_rds.types.data_group_restore_window

    out: DataGroupRestoreWindowList = []
    for child in el.findall("DataGroupRestoreWindow"):
        out.append(capo_rds.types.data_group_restore_window._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DataGroupRestoreWindowList:
    import capo_rds.types.data_group_restore_window

    out: DataGroupRestoreWindowList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.data_group_restore_window._deserialize_query(child))
    return out
