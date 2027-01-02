"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceIdentifierSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.resource_identifier_summary

ResourceIdentifierSummaries: TypeAlias = list[
    "capo_cloudformation.types.resource_identifier_summary.ResourceIdentifierSummary"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ResourceIdentifierSummaries:
    import capo_cloudformation.types.resource_identifier_summary

    out: ResourceIdentifierSummaries = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.resource_identifier_summary._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ResourceIdentifierSummaries:
    import capo_cloudformation.types.resource_identifier_summary

    out: ResourceIdentifierSummaries = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.resource_identifier_summary._deserialize_query(
                child
            )
        )
    return out
