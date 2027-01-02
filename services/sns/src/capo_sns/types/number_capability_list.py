"""Generated from Smithy shape ``com.amazonaws.sns#NumberCapabilityList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_sns._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sns.types.number_capability

NumberCapabilityList: TypeAlias = list[
    "capo_sns.types.number_capability.NumberCapability"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> NumberCapabilityList:
    import capo_sns.types.number_capability

    out: NumberCapabilityList = []
    for child in el.findall("member"):
        out.append(capo_sns.types.number_capability._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> NumberCapabilityList:
    import capo_sns.types.number_capability

    out: NumberCapabilityList = []
    for child in parent.findall(tag):
        out.append(capo_sns.types.number_capability._deserialize_query(child))
    return out
