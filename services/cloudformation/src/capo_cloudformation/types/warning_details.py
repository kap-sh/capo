"""Generated from Smithy shape ``com.amazonaws.cloudformation#WarningDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.warning_detail

WarningDetails: TypeAlias = list[
    "capo_cloudformation.types.warning_detail.WarningDetail"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> WarningDetails:
    import capo_cloudformation.types.warning_detail

    out: WarningDetails = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.warning_detail._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> WarningDetails:
    import capo_cloudformation.types.warning_detail

    out: WarningDetails = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.warning_detail._deserialize_query(child))
    return out
