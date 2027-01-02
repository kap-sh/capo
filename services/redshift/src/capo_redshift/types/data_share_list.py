"""Generated from Smithy shape ``com.amazonaws.redshift#DataShareList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.data_share

DataShareList: TypeAlias = list["capo_redshift.types.data_share.DataShare"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DataShareList:
    import capo_redshift.types.data_share

    out: DataShareList = []
    for child in el.findall("member"):
        out.append(capo_redshift.types.data_share._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DataShareList:
    import capo_redshift.types.data_share

    out: DataShareList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.data_share._deserialize_query(child))
    return out
