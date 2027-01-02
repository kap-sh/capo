"""Generated from Smithy shape ``com.amazonaws.redshift#SourceIdsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.string

SourceIdsList: TypeAlias = list["capo_redshift.types.string.String"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: SourceIdsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.SourceId.{n}", str(item)))


def _deserialize_query(el: Element) -> SourceIdsList:
    out: SourceIdsList = []
    for child in el.findall("SourceId"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: SourceIdsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(parent: Element, tag: str) -> SourceIdsList:
    out: SourceIdsList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
