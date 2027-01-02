"""Generated from Smithy shape ``com.amazonaws.redshift#SnapshotIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.string

SnapshotIdentifierList: TypeAlias = list["capo_redshift.types.string.String"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: SnapshotIdentifierList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.String.{n}", str(item)))


def _deserialize_query(el: Element) -> SnapshotIdentifierList:
    out: SnapshotIdentifierList = []
    for child in el.findall("String"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: SnapshotIdentifierList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(parent: Element, tag: str) -> SnapshotIdentifierList:
    out: SnapshotIdentifierList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
