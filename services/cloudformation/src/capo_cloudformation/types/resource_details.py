"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.resource_detail

ResourceDetails: TypeAlias = list[
    "capo_cloudformation.types.resource_detail.ResourceDetail"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ResourceDetails:
    import capo_cloudformation.types.resource_detail

    out: ResourceDetails = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.resource_detail._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ResourceDetails:
    import capo_cloudformation.types.resource_detail

    out: ResourceDetails = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.resource_detail._deserialize_query(child))
    return out
