"""Generated from Smithy shape ``com.amazonaws.cloudformation#TypeSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.type_summary

TypeSummaries: TypeAlias = list["capo_cloudformation.types.type_summary.TypeSummary"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TypeSummaries:
    import capo_cloudformation.types.type_summary

    out: TypeSummaries = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.type_summary._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> TypeSummaries:
    import capo_cloudformation.types.type_summary

    out: TypeSummaries = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.type_summary._deserialize_query(child))
    return out
