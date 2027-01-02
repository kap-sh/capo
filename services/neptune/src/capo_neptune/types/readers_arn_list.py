"""Generated from Smithy shape ``com.amazonaws.neptune#ReadersArnList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.string

ReadersArnList: TypeAlias = list["capo_neptune.types.string.String"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ReadersArnList:
    out: ReadersArnList = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ReadersArnList:
    out: ReadersArnList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
