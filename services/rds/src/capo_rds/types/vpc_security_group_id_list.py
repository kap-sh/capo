"""Generated from Smithy shape ``com.amazonaws.rds#VpcSecurityGroupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.string

VpcSecurityGroupIdList: TypeAlias = list["capo_rds.types.string.String"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: VpcSecurityGroupIdList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.VpcSecurityGroupId.{n}", str(item)))


def _deserialize_query(el: Element) -> VpcSecurityGroupIdList:
    out: VpcSecurityGroupIdList = []
    for child in el.findall("VpcSecurityGroupId"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: VpcSecurityGroupIdList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(parent: Element, tag: str) -> VpcSecurityGroupIdList:
    out: VpcSecurityGroupIdList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
