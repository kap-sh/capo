"""Generated from Smithy shape ``com.amazonaws.iam#ResourceSpecificResultListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.resource_specific_result

ResourceSpecificResultListType: TypeAlias = list[
    "capo_iam.types.resource_specific_result.ResourceSpecificResult"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ResourceSpecificResultListType:
    import capo_iam.types.resource_specific_result

    out: ResourceSpecificResultListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.resource_specific_result._deserialize_query(child))
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> ResourceSpecificResultListType:
    import capo_iam.types.resource_specific_result

    out: ResourceSpecificResultListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.resource_specific_result._deserialize_query(child))
    return out
