"""Generated from Smithy shape ``com.amazonaws.rds#SourceRegionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.source_region

SourceRegionList: TypeAlias = list["capo_rds.types.source_region.SourceRegion"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SourceRegionList:
    import capo_rds.types.source_region

    out: SourceRegionList = []
    for child in el.findall("SourceRegion"):
        out.append(capo_rds.types.source_region._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SourceRegionList:
    import capo_rds.types.source_region

    out: SourceRegionList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.source_region._deserialize_query(child))
    return out
