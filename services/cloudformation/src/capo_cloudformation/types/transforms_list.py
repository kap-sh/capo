"""Generated from Smithy shape ``com.amazonaws.cloudformation#TransformsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.transform_name

TransformsList: TypeAlias = list[
    "capo_cloudformation.types.transform_name.TransformName"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TransformsList:
    out: TransformsList = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> TransformsList:
    out: TransformsList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
