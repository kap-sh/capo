"""Generated from Smithy shape ``com.amazonaws.rds#BranchList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.branch

BranchList: TypeAlias = list["capo_rds.types.branch.Branch"]


# --- awsQuery ser/de ---
def serialize_query(
    value: BranchList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.branch

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.branch.serialize_query(item, pairs, f"{prefix}.Branch.{n}")


def deserialize_query(el: Element) -> BranchList:
    import capo_rds.types.branch

    out: BranchList = []
    for child in el.findall("Branch"):
        out.append(capo_rds.types.branch.deserialize_query(child))
    return out


def serialize_query_flat(
    value: BranchList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.branch

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.branch.serialize_query(item, pairs, f"{prefix}.{n}")


def deserialize_query_flat(parent: Element, tag: str) -> BranchList:
    import capo_rds.types.branch

    out: BranchList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.branch.deserialize_query(child))
    return out
