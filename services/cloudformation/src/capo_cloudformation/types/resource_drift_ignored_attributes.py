"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceDriftIgnoredAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.resource_drift_ignored_attribute

ResourceDriftIgnoredAttributes: TypeAlias = list[
    "capo_cloudformation.types.resource_drift_ignored_attribute.ResourceDriftIgnoredAttribute"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ResourceDriftIgnoredAttributes:
    import capo_cloudformation.types.resource_drift_ignored_attribute

    out: ResourceDriftIgnoredAttributes = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.resource_drift_ignored_attribute._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> ResourceDriftIgnoredAttributes:
    import capo_cloudformation.types.resource_drift_ignored_attribute

    out: ResourceDriftIgnoredAttributes = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.resource_drift_ignored_attribute._deserialize_query(
                child
            )
        )
    return out
