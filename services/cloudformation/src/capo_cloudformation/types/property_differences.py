"""Generated from Smithy shape ``com.amazonaws.cloudformation#PropertyDifferences``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.property_difference

PropertyDifferences: TypeAlias = list[
    "capo_cloudformation.types.property_difference.PropertyDifference"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> PropertyDifferences:
    import capo_cloudformation.types.property_difference

    out: PropertyDifferences = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.property_difference.deserialize_query(child)
        )
    return out


def deserialize_query_flat(parent: Element, tag: str) -> PropertyDifferences:
    import capo_cloudformation.types.property_difference

    out: PropertyDifferences = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.property_difference.deserialize_query(child)
        )
    return out
