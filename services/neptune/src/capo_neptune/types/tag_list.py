"""Generated from Smithy shape ``com.amazonaws.neptune#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.tag

TagList: TypeAlias = list["capo_neptune.types.tag.Tag"]


# --- awsQuery ser/de ---
def _serialize_query(value: TagList, pairs: list[tuple[str, str]], prefix: str) -> None:
    import capo_neptune.types.tag

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_neptune.types.tag._serialize_query(item, pairs, f"{prefix}.Tag.{n}")


def _deserialize_query(el: Element) -> TagList:
    import capo_neptune.types.tag

    out: TagList = []
    for child in el.findall("Tag"):
        out.append(capo_neptune.types.tag._deserialize_query(child))
    return out


def _serialize_query_flat(
    value: TagList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_neptune.types.tag

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_neptune.types.tag._serialize_query(item, pairs, f"{prefix}.{n}")


def _deserialize_query_flat(parent: Element, tag: str) -> TagList:
    import capo_neptune.types.tag

    out: TagList = []
    for child in parent.findall(tag):
        out.append(capo_neptune.types.tag._deserialize_query(child))
    return out
