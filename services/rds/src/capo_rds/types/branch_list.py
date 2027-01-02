"""Generated from Smithy shape ``com.amazonaws.rds#BranchList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.branch

BranchList: TypeAlias = list["capo_rds.types.branch.Branch"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> BranchList:
    import capo_rds.types.branch

    out: BranchList = []
    for child in el.findall("Branch"):
        out.append(capo_rds.types.branch._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> BranchList:
    import capo_rds.types.branch

    out: BranchList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.branch._deserialize_query(child))
    return out
