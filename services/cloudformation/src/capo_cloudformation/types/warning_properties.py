"""Generated from Smithy shape ``com.amazonaws.cloudformation#WarningProperties``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.warning_property

WarningProperties: TypeAlias = list[
    "capo_cloudformation.types.warning_property.WarningProperty"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> WarningProperties:
    import capo_cloudformation.types.warning_property

    out: WarningProperties = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.warning_property._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> WarningProperties:
    import capo_cloudformation.types.warning_property

    out: WarningProperties = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.warning_property._deserialize_query(child))
    return out
