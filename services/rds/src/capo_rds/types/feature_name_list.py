"""Generated from Smithy shape ``com.amazonaws.rds#FeatureNameList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.string

FeatureNameList: TypeAlias = list["capo_rds.types.string.String"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> FeatureNameList:
    out: FeatureNameList = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> FeatureNameList:
    out: FeatureNameList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
