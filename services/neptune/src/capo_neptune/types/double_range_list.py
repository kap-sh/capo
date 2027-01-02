"""Generated from Smithy shape ``com.amazonaws.neptune#DoubleRangeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.double_range

DoubleRangeList: TypeAlias = list["capo_neptune.types.double_range.DoubleRange"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DoubleRangeList:
    import capo_neptune.types.double_range

    out: DoubleRangeList = []
    for child in el.findall("DoubleRange"):
        out.append(capo_neptune.types.double_range._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DoubleRangeList:
    import capo_neptune.types.double_range

    out: DoubleRangeList = []
    for child in parent.findall(tag):
        out.append(capo_neptune.types.double_range._deserialize_query(child))
    return out
