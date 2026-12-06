"""Generated from Smithy shape ``com.amazonaws.rds#TableIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.table_identifier

TableIdentifierList: TypeAlias = list["capo_rds.types.table_identifier.TableIdentifier"]


# --- awsQuery ser/de ---
def serialize_query(
    value: TableIdentifierList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def deserialize_query(el: Element) -> TableIdentifierList:
    out: TableIdentifierList = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def serialize_query_flat(
    value: TableIdentifierList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def deserialize_query_flat(parent: Element, tag: str) -> TableIdentifierList:
    out: TableIdentifierList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
