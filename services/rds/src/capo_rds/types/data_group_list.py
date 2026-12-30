"""Generated from Smithy shape ``com.amazonaws.rds#DataGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.data_group

DataGroupList: TypeAlias = list["capo_rds.types.data_group.DataGroup"]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> DataGroupList:
    import capo_rds.types.data_group

    out: DataGroupList = []
    for child in el.findall("DataGroup"):
        out.append(capo_rds.types.data_group.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> DataGroupList:
    import capo_rds.types.data_group

    out: DataGroupList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.data_group.deserialize_query(child))
    return out
