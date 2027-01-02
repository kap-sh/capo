"""Generated from Smithy shape ``com.amazonaws.route53#ChangeBatchSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.change_batch_summary

ChangeBatchSummaries: TypeAlias = list[
    "capo_route_53.types.change_batch_summary.ChangeBatchSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ChangeBatchSummaries:
    import capo_route_53.types.change_batch_summary

    out: ChangeBatchSummaries = []
    for child in el.findall("ChangeBatchSummary"):
        out.append(capo_route_53.types.change_batch_summary._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> ChangeBatchSummaries:
    import capo_route_53.types.change_batch_summary

    out: ChangeBatchSummaries = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.change_batch_summary._deserialize_xml(child))
    return out
