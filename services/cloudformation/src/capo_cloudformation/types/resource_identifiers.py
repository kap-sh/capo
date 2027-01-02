"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.resource_identifier_property_key

ResourceIdentifiers: TypeAlias = list[
    "capo_cloudformation.types.resource_identifier_property_key.ResourceIdentifierPropertyKey"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ResourceIdentifiers:
    out: ResourceIdentifiers = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ResourceIdentifiers:
    out: ResourceIdentifiers = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
