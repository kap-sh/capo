"""Generated from Smithy shape ``com.amazonaws.cloudformation#Changes``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.change

Changes: TypeAlias = list["capo_cloudformation.types.change.Change"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Changes:
    import capo_cloudformation.types.change

    out: Changes = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.change._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> Changes:
    import capo_cloudformation.types.change

    out: Changes = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.change._deserialize_query(child))
    return out
