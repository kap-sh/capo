"""Generated from Smithy shape ``com.amazonaws.elasticache#OutpostArnsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.string

OutpostArnsList: TypeAlias = list["capo_elasticache.types.string.String"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: OutpostArnsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.OutpostArn.{n}", str(item)))


def _deserialize_query(el: Element) -> OutpostArnsList:
    out: OutpostArnsList = []
    for child in el.findall("OutpostArn"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: OutpostArnsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(parent: Element, tag: str) -> OutpostArnsList:
    out: OutpostArnsList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
