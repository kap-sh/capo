"""Generated from Smithy shape ``com.amazonaws.cloudformation#ScannedResources``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.scanned_resource

ScannedResources: TypeAlias = list[
    "capo_cloudformation.types.scanned_resource.ScannedResource"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ScannedResources:
    import capo_cloudformation.types.scanned_resource

    out: ScannedResources = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.scanned_resource._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ScannedResources:
    import capo_cloudformation.types.scanned_resource

    out: ScannedResources = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.scanned_resource._deserialize_query(child))
    return out
