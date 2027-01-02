"""Generated from Smithy shape ``com.amazonaws.route53#CollectionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.collection_summary

CollectionSummaries: TypeAlias = list[
    "capo_route_53.types.collection_summary.CollectionSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CollectionSummaries:
    import capo_route_53.types.collection_summary

    out: CollectionSummaries = []
    for child in el.findall("member"):
        out.append(capo_route_53.types.collection_summary._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> CollectionSummaries:
    import capo_route_53.types.collection_summary

    out: CollectionSummaries = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.collection_summary._deserialize_xml(child))
    return out
