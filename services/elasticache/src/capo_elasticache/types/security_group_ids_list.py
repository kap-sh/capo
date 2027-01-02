"""Generated from Smithy shape ``com.amazonaws.elasticache#SecurityGroupIdsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.string

SecurityGroupIdsList: TypeAlias = list["capo_elasticache.types.string.String"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: SecurityGroupIdsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.SecurityGroupId.{n}", str(item)))


def _deserialize_query(el: Element) -> SecurityGroupIdsList:
    out: SecurityGroupIdsList = []
    for child in el.findall("SecurityGroupId"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: SecurityGroupIdsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(parent: Element, tag: str) -> SecurityGroupIdsList:
    out: SecurityGroupIdsList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
