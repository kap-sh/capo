"""Generated from Smithy shape ``com.amazonaws.redshift#IPRangeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.ip_range

IPRangeList: TypeAlias = list["capo_redshift.types.ip_range.IPRange"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> IPRangeList:
    import capo_redshift.types.ip_range

    out: IPRangeList = []
    for child in el.findall("IPRange"):
        out.append(capo_redshift.types.ip_range._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> IPRangeList:
    import capo_redshift.types.ip_range

    out: IPRangeList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.ip_range._deserialize_query(child))
    return out
